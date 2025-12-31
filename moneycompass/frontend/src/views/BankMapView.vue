<template>
  <div class="container-fluid p-0 font-monospace">
    <div class="row g-0">
      
      <div class="col-lg-3 col-md-4 bg-white border-end shadow-sm" style="height: calc(100vh - 80px); overflow-y: auto; z-index: 2;">
        <div class="p-4">
          <h4 class="fw-bold mb-4" style="font-family: 'Jua', sans-serif; color: #5D4037;">
            은행 찾기 🏦
          </h4>
          <hr class="mb-4">

          <form @submit.prevent="searchPlaces">
            <div class="mb-3">
              <label class="form-label fw-bold small text-muted">광역시 / 도</label>
              <select class="form-select rounded-3" v-model="selectedRegion">
                <option value="">선택하세요</option>
                <option v-for="region in mapInfo" :key="region.name" :value="region.name">
                  {{ region.name }}
                </option>
              </select>
            </div>

            <div class="mb-3">
              <label class="form-label fw-bold small text-muted">시 / 군 / 구</label>
              <select class="form-select rounded-3" v-model="selectedDistrict" :disabled="!selectedRegion">
                <option value="">{{ selectedRegion ? '선택하세요' : '광역시/도를 먼저 선택하세요' }}</option>
                <option v-for="district in districtOptions" :key="district" :value="district">
                  {{ district }}
                </option>
              </select>
            </div>

            <div class="mb-4">
              <label class="form-label fw-bold small text-muted">은행</label>
              <select class="form-select rounded-3" v-model="selectedBank">
                <option value="">은행을 선택하세요</option>
                <option v-for="bank in bankInfo" :key="bank" :value="bank">
                  {{ bank }}
                </option>
              </select>
            </div>

            <div class="d-grid">
              <button type="submit" class="btn btn-primary rounded-pill fw-bold py-2">
                검색하기
              </button>
            </div>
          </form>

          <div class="mt-4" v-if="places.length > 0">
            <p class="small text-muted mb-2">검색 결과: {{ places.length }}곳</p>
            <div class="list-group">
              <div 
                v-for="(place, idx) in places" 
                :key="idx"
                class="list-group-item border-0 mb-2 rounded bg-light p-3 shadow-sm hover-item"
                style="cursor: pointer;"
                @click="moveToPlace(place)"
              >
                <div class="fw-bold small mb-1">{{ place.place_name }}</div>
                <div class="text-muted mb-2" style="font-size: 0.75rem;">
                  📍 {{ place.road_address_name || place.address_name }}
                </div>
                <div class="d-flex justify-content-between align-items-center">
                  <span class="badge bg-white text-primary border" v-if="place.distance">
                    {{ place.distance }}m
                  </span>
                  <button @click.stop="getRoute(place)" class="btn btn-xs btn-outline-success rounded-pill py-1 px-2" style="font-size: 0.7rem;">
                    길찾기 🏃
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-9 col-md-8 position-relative">
        <div id="map" style="width: 100%; height: calc(100vh - 80px);"></div>
        
        <div v-if="!isMapLoaded" class="position-absolute top-50 start-50 translate-middle text-center" style="z-index: 3;">
          <div class="spinner-border text-primary" role="status"></div>
          <p class="mt-2 text-muted fw-bold">지도 로딩 중...</p>
        </div>

        <div class="position-absolute top-0 start-0 m-3 p-2 bg-white shadow-sm rounded z-3 small fw-bold border">
          🚩 출발: 멀티캠퍼스 역삼
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, watch, onMounted } from 'vue'
import axios from 'axios'

// 1. 상태 변수 및 상수
const mapInfo = ref([])
const bankInfo = ref([])
const districtOptions = ref([])
const selectedRegion = ref('')
const selectedDistrict = ref('')
const selectedBank = ref('')
const isMapLoaded = ref(false)
const places = ref([])

// F06-2: 멀티캠퍼스 역삼 좌표 (출발지)
const START_POS = { lat: 37.5012743, lng: 127.039585, name: "멀티캠퍼스 역삼" }

let map = null
let ps = null
let infowindow = null
let markers = []
let polyline = null // 경로 표시용 객체

// 2. 초기화
onMounted(async () => {
  try {
    const response = await fetch('/data/data.json')
    const data = await response.json()
    mapInfo.value = data.mapInfo
    bankInfo.value = data.bankInfo
  } catch (error) {
    console.error('데이터 로드 실패:', error)
  }

  if (window.kakao && window.kakao.maps) {
    window.kakao.maps.load(initMap)
  } else {
    const script = document.createElement('script')
    const API_KEY = import.meta.env.VITE_KAKAO_MAP_API_KEY 
    const REST_API_KEY = import.meta.env.VITE_KAKAO_REST_API_KEY
    script.src = `https://dapi.kakao.com/v2/maps/sdk.js?appkey=${API_KEY}&libraries=services&autoload=false`
    script.onload = () => window.kakao.maps.load(initMap)
    document.head.appendChild(script)
  }
})

// 3. 지도 초기화
const initMap = () => {
  const container = document.getElementById('map')
  const options = {
    center: new kakao.maps.LatLng(START_POS.lat, START_POS.lng),
    level: 3
  }
  map = new kakao.maps.Map(container, options)
  ps = new kakao.maps.services.Places()
  infowindow = new kakao.maps.InfoWindow({ zIndex: 1 })
  
  // 출발지 마커 표시
  const startMarker = new kakao.maps.Marker({
    position: new kakao.maps.LatLng(START_POS.lat, START_POS.lng),
    map: map,
    image: new kakao.maps.MarkerImage(
      'https://t1.daumcdn.net/localimg/localimages/07/mapapidoc/markerStar.png',
      new kakao.maps.Size(24, 35)
    )
  })
  
  isMapLoaded.value = true
}

// 4. 지역 선택 Watch
watch(selectedRegion, (newRegion) => {
  selectedDistrict.value = ''
  districtOptions.value = []
  if (newRegion) {
    const target = mapInfo.value.find(area => area.name === newRegion)
    if (target) districtOptions.value = target.countries
  }
})

// 5. 검색 실행 (F06-1)
const searchPlaces = () => {
  if (!map || !ps) return
  const keyword = `${selectedRegion.value} ${selectedDistrict.value} ${selectedBank.value}`.trim()
  if (!keyword) {
    alert('검색 조건을 선택해주세요!')
    return
  }
  // 기존 경로 제거
  if (polyline) polyline.setMap(null)
  ps.keywordSearch(keyword, placesSearchCB)
}

const placesSearchCB = (data, status) => {
  if (status === kakao.maps.services.Status.OK) {
    places.value = data
    displayPlaces(data)
  } else if (status === kakao.maps.services.Status.ZERO_RESULT) {
    alert('검색 결과가 없습니다.')
    places.value = []
  }
}

// 6. 마커 표시
const displayPlaces = (placesData) => {
  removeMarker()
  const bounds = new kakao.maps.LatLngBounds()
  bounds.extend(new kakao.maps.LatLng(START_POS.lat, START_POS.lng)) // 출발지 포함

  placesData.forEach(place => {
    const pos = new kakao.maps.LatLng(place.y, place.x)
    const marker = addMarker(pos)
    kakao.maps.event.addListener(marker, 'click', () => {
      displayInfowindow(marker, place.place_name)
    })
    bounds.extend(pos)
  })
  map.setBounds(bounds)
}

const addMarker = (position) => {
  const marker = new kakao.maps.Marker({ position: position })
  marker.setMap(map)
  markers.push(marker)
  return marker
}

const removeMarker = () => {
  markers.forEach(m => m.setMap(null))
  markers = []
}

const displayInfowindow = (marker, title) => {
  infowindow.setContent(`<div style="padding:5px; z-index:1; color:black; font-size:12px;">${title}</div>`)
  infowindow.open(map, marker)
}

const moveToPlace = (place) => {
  const moveLatLon = new kakao.maps.LatLng(place.y, place.x)
  map.panTo(moveLatLon)
  displayInfowindow(markers[places.value.indexOf(place)], place.place_name)
}

// 7. F06-2: 경로 안내 기능 (Kakao Mobility API)
const getRoute = async (place) => {
  // 기존 폴리라인 제거
  if (polyline) polyline.setMap(null)

  const REST_API_KEY = import.meta.env.VITE_KAKAO_REST_API_KEY // .env에 REST API 키 저장 필요
  const origin = `${START_POS.lng},${START_POS.lat}`
  const destination = `${place.x},${place.y}`

  try {
    const response = await axios.get('https://apis-navi.kakaomobility.com/v1/directions', {
      params: {
        origin: origin,
        destination: destination,
        priority: 'RECOMMEND',
      },
      headers: {
        Authorization: `KakaoAK ${REST_API_KEY}`
      }
    })

    const linePath = []
    const roads = response.data.routes[0].sections[0].roads
    
    roads.forEach(road => {
      road.vertexes.forEach((vertex, index) => {
        if (index % 2 === 0) {
          linePath.push(new kakao.maps.LatLng(road.vertexes[index + 1], road.vertexes[index]))
        }
      })
    })

    polyline = new kakao.maps.Polyline({
      path: linePath,
      strokeWeight: 5,
      strokeColor: '#FF4E50',
      strokeOpacity: 0.8,
      strokeStyle: 'solid'
    })

    polyline.setMap(map)
    
    // 경로가 다 보이도록 지도 범위 조정
    const bounds = new kakao.maps.LatLngBounds()
    bounds.extend(new kakao.maps.LatLng(START_POS.lat, START_POS.lng))
    bounds.extend(new kakao.maps.LatLng(place.y, place.x))
    map.setBounds(bounds)

  } catch (error) {
    console.error('경로 안내 실패:', error)
    alert('모빌리티 API 호출에 실패했습니다. REST API 키를 확인하세요.')
  }
}
</script>

<style scoped>
.form-select:focus {
  border-color: #FFAB91;
  box-shadow: 0 0 0 0.25rem rgba(255, 171, 145, 0.25);
}

.hover-item:hover {
  background-color: #FFF3E0 !important;
  transform: translateY(-2px);
  transition: all 0.2s ease;
}

/* 스크롤바 커스텀 */
::-webkit-scrollbar {
  width: 6px;
}
::-webkit-scrollbar-thumb {
  background: #D7CCC8;
  border-radius: 4px;
}
::-webkit-scrollbar-track {
  background: #f1f1f1;
}

.btn-xs {
  padding: 0.2rem 0.4rem;
  font-size: 0.7rem;
}
</style>