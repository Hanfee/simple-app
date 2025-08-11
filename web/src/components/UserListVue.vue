<template>
  <div>
    <h1>用户列表</h1>
    <table v-if="users.length">
      <thead>
        <tr>
          <th>ID</th>
          <th>用户名</th>
          <th>Email</th>
          <th>创建时间</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="user in users" :key="user.id">
          <td>{{ user.id }}</td>
          <td>{{ user.username }}</td>
          <td>{{ user.email }}</td>
          <td>{{ formatTime(user.created_at) }}</td>
        </tr>
      </tbody>
    </table>
    <p v-else>加载中...</p>
  </div>
</template>

<script setup>
import axios from 'axios'
import { onMounted, ref } from 'vue'

const users = ref([])

const formatTime = (timestamp) => {
  return new Date(timestamp).toLocaleString()
}

onMounted(async () => {
  try {
    const res = await axios.get('http://localhost:8000/users')
    users.value = res.data
  } catch (err) {
    console.error('加载用户失败：', err)
  }
})
</script>
