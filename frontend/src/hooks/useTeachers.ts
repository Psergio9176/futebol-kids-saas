import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import api from '../services/api'
import type { Teacher, PaginatedResponse } from '../types'

export function useTeachers(params: { page?: number; search?: string } = {}) {
  return useQuery<PaginatedResponse<Teacher>>({
    queryKey: ['teachers', params],
    queryFn: () => api.get('/teachers', { params }).then((res) => res.data),
  })
}

export function useCreateTeacher() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: (data: Partial<Teacher>) => api.post('/teachers', data).then((res) => res.data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['teachers'] })
    },
  })
}

export function useDeleteTeacher() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: (id: string) => api.delete(`/teachers/${id}`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['teachers'] })
    },
  })
}
