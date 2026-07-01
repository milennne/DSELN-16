import json
import boto3
from boto3.dynamodb.conditions import Key
from decimal import Decimal

# Cliente de DynamoDB
dynamodb = boto3.resource('dynamodb')
tabla = dynamodb.Table('EstudiantesEvento')

# Headers CORS para que se pueda probar desde web/Postman sin problemas
HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Allow-Methods": "OPTIONS,POST,GET,DELETE"
}


def respuesta(status_code, body_dict):
    return {
        "statusCode": status_code,
        "headers": HEADERS,
        "body": json.dumps(body_dict, ensure_ascii=False, default=str)
    }


def lambda_handler(event, context):
    metodo = event.get("httpMethod")
    path_params = event.get("pathParameters") or {}
    estudiante_id = path_params.get("id")

    try:
        # ---------- POST /estudiantes ----------
        if metodo == "POST":
            body = json.loads(event.get("body") or "{}")

            campos_requeridos = ["id", "nombres", "apellidos", "correo", "carrera", "ciclo", "fechaRegistro"]
            faltantes = [c for c in campos_requeridos if c not in body or body[c] == ""]
            if faltantes:
                return respuesta(400, {"mensaje": f"Faltan campos obligatorios: {', '.join(faltantes)}"})

            tabla.put_item(Item=body)
            return respuesta(201, {"mensaje": "Estudiante registrado correctamente", "id": body["id"]})

        # ---------- GET /estudiantes/{id} ----------
        elif metodo == "GET" and estudiante_id:
            resultado = tabla.get_item(Key={"id": estudiante_id})
            item = resultado.get("Item")
            if not item:
                return respuesta(404, {"mensaje": "No se encontró el estudiante solicitado"})
            return respuesta(200, item)

        # ---------- GET /estudiantes ----------
        elif metodo == "GET":
            resultado = tabla.scan()
            items = resultado.get("Items", [])
            return respuesta(200, items)

        # ---------- DELETE /estudiantes/{id} ----------
        elif metodo == "DELETE" and estudiante_id:
            resultado = tabla.get_item(Key={"id": estudiante_id})
            if "Item" not in resultado:
                return respuesta(404, {"mensaje": "No se encontró el estudiante solicitado"})

            tabla.delete_item(Key={"id": estudiante_id})
            return respuesta(200, {"mensaje": "Estudiante eliminado correctamente", "id": estudiante_id})

        # ---------- OPTIONS (preflight CORS) ----------
        elif metodo == "OPTIONS":
            return respuesta(200, {})

        else:
            return respuesta(400, {"mensaje": "Método o ruta no soportada"})

    except Exception as e:
        return respuesta(500, {"mensaje": "Error interno del servidor", "error": str(e)})
