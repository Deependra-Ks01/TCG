import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE || 'http://localhost:8000/api',
  timeout: 60_000,
})

export async function generateTests({ input, type, mode }) {
  const { data } = await api.post('/generate/', { input, type, mode })
  return data
}

export async function healFailingTest({ failing_test, error_msg }) {
  const { data } = await api.post('/heal/', { failing_test, error_msg })
  return data
}

export async function exportCiWorkflow({ framework, tests }) {
  const { data } = await api.post('/ci-export/', { framework, tests })
  return data
}

export async function signup({ username, email, password }) {
  const { data } = await api.post('/auth/signup/', { username, email, password })
  return data
}

export async function login({ username, password }) {
  const { data } = await api.post('/auth/login/', { username, password })
  return data
}
