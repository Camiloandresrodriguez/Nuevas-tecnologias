'------------------Comparacion de duracion de cursos-------------------'
otros_cursos_de_python_tiempo_min = 2.5
otros_cursos_de_python_tiempo_max = 7
otros_cursos_de_python_tiempo_prom = 4
este_curso = 1.5

'--------------------Duracion video sin editar--------------------------'
duraciom_tiempo_sin_editar_otros_cursos = 5
duraciom_tiempo_sin_editar_este_curso = 3.5

'-------------Calcular la diferencia de duracion entre cursos------------'
diferencia_con_tiempo_min = 100 - este_curso/otros_cursos_de_python_tiempo_min * 100
diferencia_con_tiempo_max = 100 - este_curso * 1000 // otros_cursos_de_python_tiempo_max / 10
diferencia_con_tiempo_prom = 100 - este_curso / otros_cursos_de_python_tiempo_prom * 100

print('-------------Calcular la diferencia de duracion entre cursos sin editar------------')
#EJERCICIO B SE MUESTRA LA DIFERENCIA DE DURACION DE VIDEO SIN EDITAR
diferencia_de_tiempo_sin_editar_otros_cursos = 100 - otros_cursos_de_python_tiempo_prom // duraciom_tiempo_sin_editar_otros_cursos / 10

#EJERCICIO A SE MUESTRA LAS DIFERENCIAS DE DURACION ENTRE CURSOS
print(f'este curso dura un {diferencia_con_tiempo_min}% menos que el otro curso mas rapido')
print(f'este curso dura un {diferencia_con_tiempo_max}% menos que el otro curso mas rapido')
print(f'este curso dura un {diferencia_con_tiempo_prom}% menos que el otro curso mas rapido')

print('---------------------Equivalencia de cantidad de horas entre este curso y otros cursos-------------------')
print(f'ver 10 horas de este curso equivale a ver {otros_cursos_de_python_tiempo_prom * 100 // este_curso /10} horas de otrops cursos')
print(f'ver 10 horas de otros cursos equivale a ver {este_curso * 100 // otros_cursos_de_python_tiempo_prom /10} horas de este curso')