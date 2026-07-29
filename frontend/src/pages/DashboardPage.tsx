import { useQuery } from '@tanstack/react-query'
import api from '../services/api'
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card'
import { Skeleton } from '../components/ui/skeleton'
import {
  Users,
  UserCheck,
  UserPlus,
  DollarSign,
  AlertTriangle,
  CalendarDays,
  GraduationCap,
} from 'lucide-react'

interface DashboardData {
  total_students: number
  active_students: number
  new_enrollments: number
  monthly_revenue: number
  overdue_payments: number
  upcoming_due: any[]
  total_classes: number
  total_teachers: number
  birthday_students: any[]
}

export default function DashboardPage() {
  const { data, isLoading } = useQuery<DashboardData>({
    queryKey: ['dashboard'],
    queryFn: () => api.get('/dashboard').then((res) => res.data),
  })

  if (isLoading) {
    return (
      <div className="space-y-6">
        <h1 className="text-3xl font-bold">Dashboard</h1>
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          {Array.from({ length: 8 }).map((_, i) => (
            <Card key={i}>
              <CardHeader className="flex flex-row items-center justify-between pb-2">
                <Skeleton className="h-4 w-24" />
                <Skeleton className="h-4 w-4" />
              </CardHeader>
              <CardContent>
                <Skeleton className="h-8 w-16" />
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    )
  }

  const stats = [
    { title: 'Total de Alunos', value: data?.total_students || 0, icon: Users, color: 'text-blue-500' },
    { title: 'Alunos Ativos', value: data?.active_students || 0, icon: UserCheck, color: 'text-green-500' },
    { title: 'Novas Matrículas', value: data?.new_enrollments || 0, icon: UserPlus, color: 'text-purple-500' },
    { title: 'Receita do Mês', value: `R$ ${(data?.monthly_revenue || 0).toFixed(2)}`, icon: DollarSign, color: 'text-emerald-500' },
    { title: 'Mensalidades em Atraso', value: data?.overdue_payments || 0, icon: AlertTriangle, color: 'text-red-500' },
    { title: 'Próximos Vencimentos', value: data?.upcoming_due?.length || 0, icon: CalendarDays, color: 'text-orange-500' },
    { title: 'Turmas', value: data?.total_classes || 0, icon: CalendarDays, color: 'text-indigo-500' },
    { title: 'Professores', value: data?.total_teachers || 0, icon: GraduationCap, color: 'text-pink-500' },
  ]

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Dashboard</h1>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat) => (
          <Card key={stat.title}>
            <CardHeader className="flex flex-row items-center justify-between pb-2">
              <CardTitle className="text-sm font-medium text-muted-foreground">
                {stat.title}
              </CardTitle>
              <stat.icon className={`h-4 w-4 ${stat.color}`} />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stat.value}</div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}
