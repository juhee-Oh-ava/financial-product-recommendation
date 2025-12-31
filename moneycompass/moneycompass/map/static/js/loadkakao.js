function loadKakaoMap() {
    const script = document.createElement("script");
    script.src = `//dapi.kakao.com/v2/maps/sdk.js?appkey=${API_KEY}&autoload=false`;
    script.onload = function () {
        kakao.maps.load(function() {
            // 지도 초기화
            const container = document.getElementById('map');
            const options = {
                center: new kakao.maps.LatLng(33.450701, 126.570667),
                level: 3
            };
            const map = new kakao.maps.Map(container, options);
        });
    };
    document.head.appendChild(script);
}

document.addEventListener("DOMContentLoaded", function() {
    loadKakaoMap();
});

// -------------------------------------------------------------------------------------
// 은행 찾기
const bankLocatorForm = document.querySelector('#bankLocatorForm')

const regionSelect = document.querySelector('#regionSelect')
const districtSelect = document.querySelector('#districtSelect')
const bankSelect = document.querySelector('#bankSelect')

// 은행 위치 데이터 data.json 불러오기
fetch("/static/data/data.json")
    .then(response => response.json())
    .then(data => {
        console.log(data)
        // 광역시/도, 시/군/구 선택 옵션 넣기
        for (stateObject of data.mapInfo) {
            const regionOption = document.createElement('option')
            regionSelect.appendChild(regionOption)
            regionOption.textContent = stateObject.name
            
            regionOption.addEventListener('change', (e) => {
                const seletedRegionValue = e.target.value
                console.log(seletedRegionValue)

                if (seletedRegionValue.length < 7) {
                    for (country of stateObject.countries) {
                    const districtOption = document.createElement('option')
                    districtSelect.appendChild(districtOption)
                    districtOption.textContent = country
                    }
                } else {
                        const defualtOption = document.querySelector('#districtSelect > option')
                        defualtOption.textContent = '광역시/도 먼저 선택해주세요.'
                }
            })
        }
        // 은행 선택 옵션 넣기
        for (bank of data.bankInfo) {
            const bankOption = document.createElement('option')
            bankSelect.appendChild(bankOption)
            bankOption.textContent = bank
        }
    })
    .catch(err => console.error("JSON load error:", err));

