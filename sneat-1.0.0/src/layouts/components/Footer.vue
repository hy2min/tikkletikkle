<template>
  <v-footer
  app
  class="footer-styled"
  height="auto"
  elevation="0"
>
  <v-container>
    <v-row
      align="center"
      justify="space-between"
      class="flex-wrap"
    >
      <!-- 왼쪽 -->
      <v-col cols="12" sm="4" class="footer-text text-start">
        <span>&copy; {{ new Date().getFullYear() }} <strong>Team 티끌티끌</strong>. All rights reserved.</span>
      </v-col>

      <!-- 가운데 -->
      <v-col cols="12" sm="4" class="footer-text text-center">
        Built with <strong>Vue 3</strong>, <strong>Vuetify</strong>, and <strong>Django REST</strong>
      </v-col>

      <!-- 오른쪽 -->
      <v-col cols="12" sm="4" class="footer-text text-end d-flex justify-end gap-4">
        <a href="https://github.com/hy2min/ssafy_final" class="footer-link">GitHub</a>
        <a href="https://edu.ssafy.com/edu/main/index.do" class="footer-link">SSAFY</a>
      </v-col>
    </v-row>
  </v-container>
</v-footer>

</template>

<style scoped>
.footer-styled {
  padding-top: 12px;
  padding-bottom: 12px;
  font-size: 14px;
  background-color: #f9f9f9;
  color: #4e4e4e;
  line-height: 1.6;
}

.footer-text {
  font-weight: 400;
}

.footer-link {
  text-decoration: none;
  color: #1976d2;
  font-weight: 500;
}

.footer-link:hover {
  text-decoration: underline;
}
</style>
