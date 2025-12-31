<template>
  <div class="compass-wrapper">
    <svg width="120" height="120" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
      <circle cx="50" cy="50" r="45" fill="#FFF3E0" stroke="#FFAB91" stroke-width="6"/>
      <circle cx="50" cy="50" r="35" fill="white"/>
      
      <circle cx="50" cy="15" r="3" fill="#FFAB91"/>
      <circle cx="50" cy="85" r="3" fill="#FFAB91"/>
      <circle cx="15" cy="50" r="3" fill="#FFAB91"/>
      <circle cx="85" cy="50" r="3" fill="#FFAB91"/>

      <g class="bouncy-needle">
        <path d="M50 20 L60 50 L40 50 Z" fill="#FF7043" stroke="#FF7043" stroke-width="4" stroke-linejoin="round"/>
        <path d="M50 80 L60 50 L40 50 Z" fill="#D7CCC8" stroke="#D7CCC8" stroke-width="4" stroke-linejoin="round"/>
        <circle cx="50" cy="50" r="6" fill="#5D4037"/>
      </g>
      
      <path class="sparkle" d="M80 20 L82 15 L84 20 L89 22 L84 24 L82 29 L80 24 L75 22 Z" fill="#FFD54F"/>
    </svg>
  </div>
</template>

<style scoped>
.compass-wrapper {
  display: inline-block;
  filter: drop-shadow(0 4px 6px rgba(0,0,0,0.1)); /* 전체 그림자 */
}

/* 띠용~ 띠용~ 움직이는 애니메이션 */
@keyframes bounce-rotate {
  0% { transform: rotate(0deg) scale(1); }
  25% { transform: rotate(15deg) scale(1.1); }
  50% { transform: rotate(0deg) scale(1); }
  75% { transform: rotate(-15deg) scale(1.1); }
  100% { transform: rotate(0deg) scale(1); }
}

@keyframes twinkle {
  0%, 100% { opacity: 0; transform: scale(0.5); }
  50% { opacity: 1; transform: scale(1.2); }
}

.bouncy-needle {
  transform-origin: 50px 50px;
  animation: bounce-rotate 3s infinite cubic-bezier(0.68, -0.55, 0.27, 1.55); /* 젤리같은 움직임 */
}

.sparkle {
  transform-origin: 82px 22px;
  animation: twinkle 2s infinite ease-in-out;
}
</style>