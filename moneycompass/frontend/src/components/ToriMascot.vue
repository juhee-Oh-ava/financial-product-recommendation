<template>
  <div 
    class="tori-container"
    :style="{ width: size, height: size }"
    @mouseenter="isHovered = true"
    @mouseleave="isHovered = false"
    @click="handleClick"
  >
    <div class="tori-wrapper">
      <svg viewBox="0 0 240 240" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
        
        <g class="float-anim">
          
          <g transform="translate(25, 155)">
            <g transform="rotate(-15)">
              <path d="M10 20 C 10 40, 25 48, 40 40 C 50 35, 50 20, 50 20" fill="#BCAAA4" stroke="#8D6E63" stroke-width="2"/>
              <path d="M5 20 Q 30 5, 55 20" fill="#8D6E63" stroke="#5D4037" stroke-width="2"/>
              <path d="M28 10 L 32 4" stroke="#5D4037" stroke-width="3" stroke-linecap="round"/>
            </g>
            <g transform="translate(55, 0) rotate(10)">
              <path d="M12 22 C 12 42, 27 50, 42 42 C 52 37, 52 22, 52 22" fill="#D7CCC8" stroke="#8D6E63" stroke-width="2"/>
              <path d="M7 22 Q 32 5, 57 22" fill="#A1887F" stroke="#6D4C41" stroke-width="2"/>
              <path d="M32 10 L 30 4" stroke="#6D4C41" stroke-width="3" stroke-linecap="round"/>
            </g>
            <g transform="translate(115, 10) rotate(30)">
              <path d="M10 20 C 10 40, 25 45, 40 40 C 48 35, 48 20, 48 20" fill="#BCAAA4" stroke="#8D6E63" stroke-width="2"/>
              <path d="M5 20 Q 29 8, 53 20" fill="#8D6E63" stroke="#5D4037" stroke-width="2"/>
              <path d="M29 12 L 31 6" stroke="#5D4037" stroke-width="3" stroke-linecap="round"/>
            </g>
          </g>

          <g transform="translate(50, 40)">
              <path d="M140 120 C 180 130, 210 60, 170 30 C 140 0, 90 30, 110 80" 
                    fill="#C4A484" stroke="#8D6E63" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M145 110 C 175 115, 195 70, 165 45 C 145 25, 110 45, 125 80" 
                    fill="none" stroke="#EFEBE9" stroke-width="5" stroke-linecap="round" opacity="0.6"/> 

              <ellipse cx="80" cy="120" rx="55" ry="50" fill="#D7CCC8" stroke="#8D6E63" stroke-width="3"/>
              <ellipse cx="80" cy="125" rx="35" ry="40" fill="#EFEBE9"/> <ellipse cx="50" cy="165" rx="12" ry="8" fill="#D7CCC8" stroke="#8D6E63" stroke-width="3"/>
              <ellipse cx="110" cy="165" rx="12" ry="8" fill="#D7CCC8" stroke="#8D6E63" stroke-width="3"/>
          </g>

          <g transform="translate(50, 10)">
              <circle cx="80" cy="80" r="55" fill="#D7CCC8" stroke="#8D6E63" stroke-width="3"/>
              <path d="M35 45 Q20 10 60 35" fill="#D7CCC8" stroke="#8D6E63" stroke-width="3"/>
              <path d="M125 45 Q140 10 100 35" fill="#D7CCC8" stroke="#8D6E63" stroke-width="3"/>
              
              <path d="M40 40 Q30 20 55 35" fill="#EFEBE9"/>
              <path d="M120 40 Q130 20 105 35" fill="#EFEBE9"/>
              <path d="M70 35 L80 60 L90 35" fill="none" stroke="#8D6E63" stroke-width="3" stroke-linecap="round"/>

              <g class="eyes-normal" :class="{ 'hidden': isHovered }">
                <circle cx="55" cy="85" r="5" fill="#3E2723"/>
                <circle cx="105" cy="85" r="5" fill="#3E2723"/>
                <circle cx="57" cy="83" r="2" fill="white"/> <circle cx="107" cy="83" r="2" fill="white"/>
              </g>

              <g class="eyes-happy" :class="{ 'hidden': !isHovered }" transform="translate(16, 18) scale(0.8)">
                <path d="M 48 82 L 58 87 L 48 92" fill="none" stroke="#3E2723" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" />
                <path d="M 112 82 L 102 87 L 112 92" fill="none" stroke="#3E2723" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" />
              </g>

              <g class="mouth-group">
                <ellipse cx="80" cy="95" rx="8" ry="6" fill="#EFEBE9"/>
                <circle cx="80" cy="92" r="3" fill="#3E2723"/>
                <path d="M75 100 Q80 105 85 100" stroke="#3E2723" stroke-width="2" fill="none" stroke-linecap="round"/>
              </g>

              <g class="cheeks-group">
                <circle cx="45" cy="100" r="12" fill="#FFAB91" opacity="0.5" class="cheek left-cheek"/>
                <circle cx="115" cy="100" r="12" fill="#FFAB91" opacity="0.5" class="cheek right-cheek"/>
              </g>
              
              <g class="item-group" :class="{ 'show-acorn': isHovered }" transform="translate(30, 85)">
                  <g class="item-compass" :class="{ 'spin': isSpinning }" transform="scale(0.6) rotate(-10)">
                      <circle cx="50" cy="50" r="45" fill="#FFF8E1" stroke="#FF8A65" stroke-width="4"/>
                      <circle cx="50" cy="50" r="35" fill="#FFFFFF" stroke="#FFCCBC" stroke-width="2"/>
                      <g class="compass-needle">
                        <path d="M50 15 L60 50 L40 50 Z" fill="#FF5722"/>
                        <path d="M50 85 L60 50 L40 50 Z" fill="#BCAAA4"/>
                        <circle cx="50" cy="50" r="4" fill="#5D4037"/>
                      </g>
                  </g>
                  <g class="item-acorn" transform="translate(10, 5) scale(0.9)">
                    <path d="M35 40 Q 35 65 50 70 Q 65 65 65 40" fill="#8D6E63" stroke="#5D4037" stroke-width="2"/>
                    <path d="M30 40 Q 50 20 70 40" fill="#5D4037" stroke="#3E2723" stroke-width="2"/>
                    <line x1="50" y1="30" x2="52" y2="22" stroke="#3E2723" stroke-width="3" stroke-linecap="round"/>
                    <path d="M40 45 Q 42 55 40 60" stroke="#D7CCC8" stroke-width="2" stroke-linecap="round" opacity="0.5"/>
                  </g>
              </g>

              <ellipse cx="55" cy="130" rx="12" ry="10" fill="#D7CCC8" stroke="#8D6E63" stroke-width="3"/>
              <ellipse cx="105" cy="130" rx="12" ry="10" fill="#D7CCC8" stroke="#8D6E63" stroke-width="3"/>
          </g>

        </g>
      </svg>
    </div>
  </div>
</template>

<script setup>
import { ref, defineProps } from 'vue'

// 🔥 [핵심] size 프롭스 추가 (기본값 260px)
const props = defineProps({
  size: {
    type: String,
    default: '260px' 
  }
})

const isHovered = ref(false)
const isSpinning = ref(false)

const handleClick = () => {
  if (isSpinning.value) return 
  isSpinning.value = true
  setTimeout(() => {
    isSpinning.value = false
  }, 1000)
}
</script>

<style scoped>
.tori-container {
  display: inline-block;
  cursor: pointer;
  vertical-align: middle; /* 텍스트와 함께 쓸 때 정렬 맞춤 */
}

.tori-wrapper {
  width: 100%;
  height: 100%;
}

.tori-wrapper svg {
  filter: drop-shadow(0 5px 10px rgba(0,0,0,0.1));
}

.float-anim {
  animation: float 4s ease-in-out infinite;
}

/* =========================================
   애니메이션 (기존 유지)
   ========================================= */
.eyes-normal, .eyes-happy {
  transition: opacity 0.2s ease;
}

.hidden {
  opacity: 0;
}

.item-compass {
  transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  transform-origin: 50px 50px;
  opacity: 1;
}
.item-compass.spin {
  animation: spin-compass 0.8s ease-in-out;
}

.item-acorn {
  transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  transform-origin: 50px 50px;
  opacity: 0;
  transform: scale(0) translateY(30px) rotate(-30deg);
}

.show-acorn .item-compass {
  opacity: 0;
  transform: scale(0) rotate(180deg);
}

.show-acorn .item-acorn {
  opacity: 1;
  transform: scale(0.9) translateY(5px) rotate(0deg);
  transition-delay: 0.1s;
}

.compass-needle {
  transform-origin: 50px 50px;
  animation: compass-jitter 3s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-10px); }
}

@keyframes compass-jitter {
  0% { transform: rotate(-45deg); }
  50% { transform: rotate(-40deg); }
  100% { transform: rotate(-45deg); }
}

@keyframes spin-compass {
  0% { transform: scale(0.6) rotate(-10deg); }
  100% { transform: scale(0.6) rotate(350deg); }
}
</style>