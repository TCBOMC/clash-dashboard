"""Backend message localization driven by the Accept-Language request header."""
from __future__ import annotations

from contextvars import ContextVar
from typing import Any

SUPPORTED_LANGUAGES = (
    "zh-CN",
    "zh-TW",
    "en-US",
    "ja-JP",
    "ko-KR",
    "es-ES",
    "fr-FR",
    "de-DE",
    "ru-RU",
)
DEFAULT_LANGUAGE = "zh-CN"

_LANGUAGE_BY_BASE = {
    "en": "en-US",
    "ja": "ja-JP",
    "ko": "ko-KR",
    "es": "es-ES",
    "fr": "fr-FR",
    "de": "de-DE",
    "ru": "ru-RU",
}
_ZH_TW_PREFIXES = ("zh-tw", "zh-hk", "zh-mo", "zh-hant")

_current_language: ContextVar[str] = ContextVar("i18n_language", default=DEFAULT_LANGUAGE)

MESSAGES: dict[str, dict[str, str]] = {
    "zh-CN": {
        "delay.timeout": "节点测速超时",
        "delay.failed": "节点测速失败 (mihomo {status_code})",
        "sub.name_required": "订阅名称不能为空",
        "sub.file_required": "请选择配置文件",
        "sub.no_updates": "没有需要更新的参数",
        "sub.file_missing": "订阅配置文件不存在，请先点击「更新」下载或通过文件上传配置",
        "sub.invalid_yaml_b64_twice": "订阅内容不是有效的 YAML（尝试了 base64 单次和双次解码）",
        "sub.invalid_yaml_or_b64": "订阅内容不是有效的 YAML 或 base64 格式",
        "file.encoding": "文件编码不支持，请使用 UTF-8 编码的 YAML 文件",
        "file.yaml_parse": "YAML 解析失败: {error}",
        "file.save_failed": "保存配置文件失败: {error}",
        "rules.saved": "规则已保存",
        "rules.reset_done": "规则已重置，恢复到订阅原始配置",
        "mihomo.not_ready": "mihomo REST API 未在 10 秒内就绪，请检查 mihomo 日志",
    },
    "zh-TW": {
        "delay.timeout": "節點測速逾時",
        "delay.failed": "節點測速失敗 (mihomo {status_code})",
        "sub.name_required": "訂閱名稱不能為空",
        "sub.file_required": "請選擇設定檔",
        "sub.no_updates": "沒有需要更新的參數",
        "sub.file_missing": "訂閱設定檔不存在，請先點擊「更新」下載或透過檔案上傳設定",
        "sub.invalid_yaml_b64_twice": "訂閱內容不是有效的 YAML（嘗試了 base64 單次和雙次解碼）",
        "sub.invalid_yaml_or_b64": "訂閱內容不是有效的 YAML 或 base64 格式",
        "file.encoding": "檔案編碼不支援，請使用 UTF-8 編碼的 YAML 檔案",
        "file.yaml_parse": "YAML 解析失敗: {error}",
        "file.save_failed": "儲存設定檔失敗: {error}",
        "rules.saved": "規則已儲存",
        "rules.reset_done": "規則已重設，恢復到訂閱原始設定",
        "mihomo.not_ready": "mihomo REST API 未在 10 秒內就緒，請檢查 mihomo 日誌",
    },
    "en-US": {
        "delay.timeout": "Node speed test timed out",
        "delay.failed": "Node speed test failed (mihomo {status_code})",
        "sub.name_required": "Subscription name cannot be empty",
        "sub.file_required": "Please select a config file",
        "sub.no_updates": "No parameters to update",
        "sub.file_missing": "Subscription config file not found. Click Update to download it or upload a file.",
        "sub.invalid_yaml_b64_twice": "Subscription content is not valid YAML (tried single and double base64 decoding)",
        "sub.invalid_yaml_or_b64": "Subscription content is not valid YAML or base64",
        "file.encoding": "Unsupported file encoding; please use a UTF-8 YAML file",
        "file.yaml_parse": "YAML parse failed: {error}",
        "file.save_failed": "Failed to save config file: {error}",
        "rules.saved": "Rules saved",
        "rules.reset_done": "Rules reset to subscription defaults",
        "mihomo.not_ready": "mihomo REST API did not become ready within 10 seconds; check mihomo logs",
    },
    "ja-JP": {
        "delay.timeout": "ノードの速度テストがタイムアウトしました",
        "delay.failed": "ノードの速度テストに失敗しました (mihomo {status_code})",
        "sub.name_required": "サブスクリプション名は空にできません",
        "sub.file_required": "設定ファイルを選択してください",
        "sub.no_updates": "更新するパラメータがありません",
        "sub.file_missing": "サブスクリプションの設定ファイルが見つかりません。「更新」をクリックしてダウンロードするか、ファイルをアップロードしてください",
        "sub.invalid_yaml_b64_twice": "サブスクリプションの内容が有効な YAML ではありません（base64 の単一・二重デコードを試行しました）",
        "sub.invalid_yaml_or_b64": "サブスクリプションの内容が有効な YAML または base64 ではありません",
        "file.encoding": "ファイルのエンコーディングに対応していません。UTF-8 でエンコードされた YAML ファイルを使用してください",
        "file.yaml_parse": "YAML の解析に失敗しました: {error}",
        "file.save_failed": "設定ファイルの保存に失敗しました: {error}",
        "rules.saved": "ルールを保存しました",
        "rules.reset_done": "ルールをリセットし、サブスクリプションの元の設定に戻しました",
        "mihomo.not_ready": "mihomo REST API が 10 秒以内に起動しませんでした。mihomo のログを確認してください",
    },
    "ko-KR": {
        "delay.timeout": "노드 속도 측정 시간 초과",
        "delay.failed": "노드 속도 측정 실패 (mihomo {status_code})",
        "sub.name_required": "구독 이름은 비워 둘 수 없습니다",
        "sub.file_required": "설정 파일을 선택하세요",
        "sub.no_updates": "업데이트할 항목이 없습니다",
        "sub.file_missing": "구독 설정 파일이 없습니다. 먼저 「업데이트」를 클릭해 다운로드하거나 파일을 업로드하세요",
        "sub.invalid_yaml_b64_twice": "구독 내용이 유효한 YAML이 아닙니다(base64 단일/이중 디코딩 시도)",
        "sub.invalid_yaml_or_b64": "구독 내용이 유효한 YAML 또는 base64가 아닙니다",
        "file.encoding": "지원하지 않는 파일 인코딩입니다. UTF-8로 인코딩된 YAML 파일을 사용하세요",
        "file.yaml_parse": "YAML 구문 분석 실패: {error}",
        "file.save_failed": "설정 파일 저장 실패: {error}",
        "rules.saved": "규칙이 저장되었습니다",
        "rules.reset_done": "규칙이 초기화되어 구독 원래 설정으로 복원되었습니다",
        "mihomo.not_ready": "mihomo REST API가 10초 내에 준비되지 않았습니다. mihomo 로그를 확인하세요",
    },
    "es-ES": {
        "delay.timeout": "Tiempo de espera agotado en la prueba de velocidad del nodo",
        "delay.failed": "Error en la prueba de velocidad del nodo (mihomo {status_code})",
        "sub.name_required": "El nombre de la suscripción no puede estar vacío",
        "sub.file_required": "Selecciona un archivo de configuración",
        "sub.no_updates": "No hay parámetros que actualizar",
        "sub.file_missing": "No se encontró el archivo de configuración de la suscripción. Haz clic en «Actualizar» para descargarlo o sube un archivo.",
        "sub.invalid_yaml_b64_twice": "El contenido de la suscripción no es YAML válido (se intentó decodificar base64 una y dos veces)",
        "sub.invalid_yaml_or_b64": "El contenido de la suscripción no es YAML ni base64 válido",
        "file.encoding": "Codificación de archivo no compatible; usa un archivo YAML codificado en UTF-8",
        "file.yaml_parse": "Error al analizar YAML: {error}",
        "file.save_failed": "Error al guardar el archivo de configuración: {error}",
        "rules.saved": "Reglas guardadas",
        "rules.reset_done": "Reglas restablecidas a la configuración original de la suscripción",
        "mihomo.not_ready": "La API REST de mihomo no estuvo lista en 10 segundos; revisa los registros de mihomo",
    },
    "fr-FR": {
        "delay.timeout": "Délai dépassé lors du test de vitesse du nœud",
        "delay.failed": "Échec du test de vitesse du nœud (mihomo {status_code})",
        "sub.name_required": "Le nom de l'abonnement ne peut pas être vide",
        "sub.file_required": "Veuillez sélectionner un fichier de configuration",
        "sub.no_updates": "Aucun paramètre à mettre à jour",
        "sub.file_missing": "Fichier de configuration de l'abonnement introuvable. Cliquez sur « Mettre à jour » pour le télécharger ou importez un fichier.",
        "sub.invalid_yaml_b64_twice": "Le contenu de l'abonnement n'est pas un YAML valide (décodage base64 simple et double tentés)",
        "sub.invalid_yaml_or_b64": "Le contenu de l'abonnement n'est ni YAML ni base64 valide",
        "file.encoding": "Encodage de fichier non pris en charge ; utilisez un fichier YAML encodé en UTF-8",
        "file.yaml_parse": "Échec de l'analyse YAML : {error}",
        "file.save_failed": "Échec de l'enregistrement du fichier de configuration : {error}",
        "rules.saved": "Règles enregistrées",
        "rules.reset_done": "Règles réinitialisées à la configuration d'origine de l'abonnement",
        "mihomo.not_ready": "L'API REST mihomo n'était pas prête en 10 secondes ; vérifiez les journaux mihomo",
    },
    "de-DE": {
        "delay.timeout": "Zeitüberschreitung beim Geschwindigkeitstest des Knotens",
        "delay.failed": "Geschwindigkeitstest des Knotens fehlgeschlagen (mihomo {status_code})",
        "sub.name_required": "Der Abonnementname darf nicht leer sein",
        "sub.file_required": "Bitte eine Konfigurationsdatei auswählen",
        "sub.no_updates": "Keine zu aktualisierenden Parameter",
        "sub.file_missing": "Abonnement-Konfigurationsdatei nicht gefunden. Klicke auf „Aktualisieren“, um sie herunterzuladen, oder lade eine Datei hoch.",
        "sub.invalid_yaml_b64_twice": "Der Abonnementinhalt ist kein gültiges YAML (einfache und doppelte Base64-Dekodierung versucht)",
        "sub.invalid_yaml_or_b64": "Der Abonnementinhalt ist kein gültiges YAML oder Base64",
        "file.encoding": "Nicht unterstützte Dateikodierung; bitte eine UTF-8-kodierte YAML-Datei verwenden",
        "file.yaml_parse": "YAML-Analyse fehlgeschlagen: {error}",
        "file.save_failed": "Speichern der Konfigurationsdatei fehlgeschlagen: {error}",
        "rules.saved": "Regeln gespeichert",
        "rules.reset_done": "Regeln auf die ursprüngliche Abonnementkonfiguration zurückgesetzt",
        "mihomo.not_ready": "Die mihomo-REST-API war nicht innerhalb von 10 Sekunden bereit; prüfe die mihomo-Protokolle",
    },
    "ru-RU": {
        "delay.timeout": "Тайм-аут проверки скорости узла",
        "delay.failed": "Ошибка проверки скорости узла (mihomo {status_code})",
        "sub.name_required": "Название подписки не может быть пустым",
        "sub.file_required": "Выберите файл конфигурации",
        "sub.no_updates": "Нет параметров для обновления",
        "sub.file_missing": "Файл конфигурации подписки не найден. Нажмите «Обновить», чтобы загрузить его, или загрузите файл.",
        "sub.invalid_yaml_b64_twice": "Содержимое подписки не является корректным YAML (попытка декодирования base64 один и два раза)",
        "sub.invalid_yaml_or_b64": "Содержимое подписки не является корректным YAML или base64",
        "file.encoding": "Неподдерживаемая кодировка файла; используйте YAML-файл в UTF-8",
        "file.yaml_parse": "Ошибка разбора YAML: {error}",
        "file.save_failed": "Ошибка сохранения файла конфигурации: {error}",
        "rules.saved": "Правила сохранены",
        "rules.reset_done": "Правила сброшены к исходной конфигурации подписки",
        "mihomo.not_ready": "REST API mihomo не был готов за 10 секунд; проверьте журналы mihomo",
    },
}


def _match_language(token: str) -> str | None:
    token = token.strip().lower()
    if not token:
        return None
    if token.startswith("zh"):
        for prefix in _ZH_TW_PREFIXES:
            if token.startswith(prefix):
                return "zh-TW"
        return "zh-CN"
    base = token.split("-")[0]
    return _LANGUAGE_BY_BASE.get(base)


def parse_accept_language(header: str | None) -> str:
    if not header:
        return DEFAULT_LANGUAGE
    for part in header.split(","):
        token = part.split(";")[0].strip().lower()
        matched = _match_language(token)
        if matched and matched in SUPPORTED_LANGUAGES:
            return matched
    return DEFAULT_LANGUAGE


def set_language(lang: str) -> None:
    _current_language.set(lang if lang in SUPPORTED_LANGUAGES else DEFAULT_LANGUAGE)


def get_language() -> str:
    return _current_language.get()


def t(key: str, **kwargs: Any) -> str:
    text = MESSAGES.get(get_language(), MESSAGES[DEFAULT_LANGUAGE]).get(key)
    if text is None:
        text = MESSAGES[DEFAULT_LANGUAGE].get(key, key)
    return text.format(**kwargs) if kwargs else text
