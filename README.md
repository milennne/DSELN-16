# Registro Cloud Innovation Day

Aplicación serverless en AWS para registrar, listar, consultar y eliminar estudiantes inscritos en el evento académico **Cloud Innovation Day**, desarrollada como parte del Laboratorio N° 16 del curso Desarrollo de Soluciones en la Nube (Tecsup).

## Arquitectura

```
Cliente / Postman / Frontend
        |
        v
Amazon API Gateway  (API-EstudiantesEvento — stage prod)
        |
        v
AWS Lambda  (FuncionEstudiantesEvento)
        |
        v
Amazon DynamoDB  (tabla EstudiantesEvento)
```

La función Lambda tiene asignado el rol IAM `LambdaEstudiantesRole`, con permisos para operar sobre DynamoDB y escribir logs en Amazon CloudWatch.

## Servicios AWS utilizados

- AWS Lambda
- Amazon API Gateway (REST API)
- Amazon DynamoDB
- AWS IAM
- Amazon CloudWatch

## Estructura del repositorio

```
registro-cloud-innovation-day/
├── lambda_function.py                              # Código fuente de la función Lambda
├── iam-policy.json                                 # Política de permisos IAM (DynamoDB + CloudWatch Logs)
├── trust-policy.json                                # Política de confianza para que Lambda asuma el rol
├── RegistroCloudInnovationDay.postman_collection.json  # Colección de Postman con las pruebas
└── README.md
```

## Modelo de datos

Tabla DynamoDB `EstudiantesEvento` — clave primaria `id` (String).

| Campo          | Descripción                        | Obligatorio |
|----------------|-------------------------------------|-------------|
| id             | Identificador único del estudiante  | Sí |
| nombres        | Nombres del estudiante              | Sí |
| apellidos      | Apellidos del estudiante            | Sí |
| correo         | Correo institucional                | Sí |
| carrera        | Carrera profesional                 | Sí |
| ciclo          | Ciclo académico                     | Sí |
| fechaRegistro  | Fecha de inscripción                | Sí |

## Endpoints

| Método | Endpoint                | Descripción                    |
|--------|--------------------------|---------------------------------|
| POST   | `/estudiantes`           | Registrar un nuevo estudiante  |
| GET    | `/estudiantes`           | Listar todos los estudiantes   |
| GET    | `/estudiantes/{id}`      | Consultar un estudiante por ID |
| DELETE | `/estudiantes/{id}`      | Eliminar un estudiante         |

**URL base desplegada:**
```
https://19e5cq08el.execute-api.us-east-2.amazonaws.com/prod
```

## Ejemplo de uso

**Registrar estudiante**

```
POST /estudiantes
Content-Type: application/json

{
  "id": "E001",
  "nombres": "Luis Ángel",
  "apellidos": "Campos Valenzuela",
  "correo": "luis.campos@tecsup.edu.pe",
  "carrera": "Diseño y Desarrollo de Software",
  "ciclo": "5",
  "fechaRegistro": "2026-06-30"
}
```

Respuesta:

```json
{
  "mensaje": "Estudiante registrado correctamente",
  "id": "E001"
}
```

## Despliegue

1. Crear la tabla DynamoDB `EstudiantesEvento` con clave de partición `id` (String).
2. Crear el rol IAM `LambdaEstudiantesRole` (trust policy: `trust-policy.json`) y adjuntarle la política `iam-policy.json`.
3. Crear la función Lambda `FuncionEstudiantesEvento` (runtime Python) usando el código de `lambda_function.py`, con el rol anterior.
4. Crear una API REST en API Gateway con los recursos `/estudiantes` y `/estudiantes/{id}`, conectando cada método (POST, GET, DELETE) a la función Lambda mediante integración de proxy.
5. Desplegar la API en un stage (`prod`).

## Pruebas

Importa `RegistroCloudInnovationDay.postman_collection.json` en Postman. La colección incluye las 4 peticiones con la variable `base_url` ya configurada.

## Autor

Milene Almendra Fuentes Olarte — Tecsup, Desarrollo de Soluciones en la Nube.
