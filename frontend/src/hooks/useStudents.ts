import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import api from '../services/api'
import type { Student, PaginatedResponse } from '../types'

interface UseStudentsParams {
  page?: number
  perPage?: number
  search?: string
  category_id?: string
  teacher_id?: string
  class_id?: string
  status?: string
}

export function useStudents(params: UseStudentsParams = {}) {
  return useQuery<PaginatedResponse<Student>>({
    queryKey: ['students', params],
    queryFn: () =>
      api.get('/students', { params: { ...params, per_page: params.perPage } }).then((res) => res.data),
  })
}

export function useCreateStudent() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: (data: Partial<Student>) => api.post('/students', data).then((res) => res.data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['students'] })
    },
  })
}

export function useUpdateStudent() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: ({ id, data }: { id: string; data: Partial<Student> }) =>
      api.put(`/students/${id}`, data).then((res) => res.data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['students'] })
    },
  })
}

export function useDeleteStudent() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: (id: string) => api.delete(`/students/${id}`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['students'] })
    },
  })
}
