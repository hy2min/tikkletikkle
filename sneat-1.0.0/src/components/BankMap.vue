<template>
  <v-container fluid class="pa-0" style="background-color: #f8f9fb">
    <v-row no-gutters>
      <!-- 좌측 선택 패널 -->
      <v-col cols="12" md="3" class="pa-6" style="background-color: #f4f3fa;">
        <v-sheet rounded="lg" elevation="1" class="pa-6">
          <v-select
            v-if="sidoList.length"
            label="시/도 선택"
            :items="sidoList"
            v-model="store.sido"
            variant="outlined"
            density="comfortable"
            color="deep-purple"
            class="mb-4"
            @update:modelValue="updateSigungu"
          />
          <v-select
            v-if="sigunguList.length"
            label="시/군/구 선택"
            :items="sigunguList"
            v-model="store.sigungu"
            variant="outlined"
            density="comfortable"
            color="deep-purple"
            class="mb-4"
          />
          <v-select
            v-if="store.mapData.bankInfo.length"
            label="은행 선택"
            :items="store.mapData.bankInfo"
            v-model="store.bank"
            variant="outlined"
            density="comfortable"
            color="deep-purple"
            class="mb-4"
          />
          <v-btn
            block
            size="large"
            rounded="lg"
            elevation="0"
            class="mt-2"
            style="background-color: #e3d7ff; color: #5e35b1"
            prepend-icon="mdi-magnify"
            @click="search"
          >
            검색
          </v-btn>

        </v-sheet>
      </v-col>

      <!-- 우측 지도 -->
      <v-col cols="12" md="9">
        <div id="map" style="height: 100vh;"></div>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { onMounted, computed, ref } from 'vue'
import { useBankMapStore } from '@/stores/map'
import axios from 'axios'

const store = useBankMapStore()
const isMapReady = ref(false)

let map, ps, infowindow, markers = [], polylines = []

const sidoList = computed(() =>
  store.mapData.mapInfo.map(region => region.name)
)

const sigunguList = computed(() => {
  const selected = store.mapData.mapInfo.find(r => r.name === store.sido)
  return selected?.countries || []
})

const updateSigungu = () => {
  const selected = store.mapData.mapInfo.find(r => r.name === store.sido)
  store.sigungu = selected?.countries?.[0] || ''
}

const search = () => {
  if (!ps) {
    alert('지도 로딩 중입니다. 잠시 후 다시 시도해 주세요.')
    return
  }

  const keyword = `${store.sido} ${store.sigungu} ${store.bank}`
  ps.keywordSearch(keyword, async (results, status) => {
    if (status !== kakao.maps.services.Status.OK) {
      alert('검색 결과 없음')
      return
    }

    markers.forEach(m => m.setMap(null))
    polylines.forEach(p => p.setMap(null))
    markers = []
    polylines = []

    const bounds = new kakao.maps.LatLngBounds()

    for (const place of results) {
      const latlng = new kakao.maps.LatLng(place.y, place.x)
      const marker = new kakao.maps.Marker({ map, position: latlng })

      kakao.maps.event.addListener(marker, 'click', async () => {
        infowindow.setContent(`<div style="padding:5px;">${place.place_name}</div>`)
        infowindow.open(map, marker)

        polylines.forEach(p => p.setMap(null))
        polylines = []

        const linePath = await getDirections(place.y, place.x)
        const polyline = new kakao.maps.Polyline({
          path: linePath,
          strokeWeight: 4,
          strokeColor: '#007aff',
          strokeOpacity: 0.8,
        })
        polyline.setMap(map)
        polylines.push(polyline)
      })

      markers.push(marker)
      bounds.extend(latlng)
    }

    map.setBounds(bounds)
  })
}

const getDirections = async (destLat, destLng) => {
  const startX = 127.039585, startY = 37.5012743
  try {
    const res = await axios.get('https://apis-navi.kakaomobility.com/v1/directions', {
      params: {
        origin: `${startX},${startY}`,
        destination: `${destLng},${destLat}`,
        priority: 'RECOMMEND'
      },
      headers: {
        Authorization: `KakaoAK ${store.API_KEY}`
      }
    })
    const roads = res.data.routes[0].sections[0].roads
    return roads.flatMap(road =>
      road.vertexes.reduce((acc, _, i) =>
        i % 2 ? [...acc, new kakao.maps.LatLng(road.vertexes[i], road.vertexes[i - 1])] : acc, []))
  } catch (e) {
    console.error("경로 요청 실패:", e)
    return []
  }
}

onMounted(async () => {
  const { data } = await axios.get('/data.json')
  store.setData(data)

  const script = document.createElement('script')
  script.src = `//dapi.kakao.com/v2/maps/sdk.js?appkey=${store.API_KEY}&autoload=false&libraries=services`
  script.onload = () => {
    kakao.maps.load(() => {
      map = new kakao.maps.Map(document.getElementById('map'), {
        center: new kakao.maps.LatLng(37.49818, 127.027386),
        level: 4
      })
      ps = new kakao.maps.services.Places()
      infowindow = new kakao.maps.InfoWindow({ zIndex: 1 })
      isMapReady.value = true
    })
  }
  document.head.appendChild(script)
})
</script>

<style scoped>
/* 여백 등 추가 커스터마이징 가능 */
</style>
