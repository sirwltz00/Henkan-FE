"""Small, dependency-free UI localization catalogue for Henkan FE.

Unknown strings deliberately fall back to English so technical diagnostics and
newer UI text remain understandable instead of being translated incorrectly.
"""
from __future__ import annotations

SUPPORTED_LANGUAGES = {
    "en": "English",
    "ja": "日本語",
    "id": "Bahasa Indonesia",
    "es": "Español",
    "zh": "简体中文",
}

_TRANSLATIONS = {
    "ja": {
        "WORKSPACE": "ワークスペース", "UTAU voicebank": "UTAU音源", "Phonetic dictionary": "発音辞書",
        "Browse…": "参照…", "Rescan": "再スキャン", "OTO Inspector": "OTOインスペクター",
        "ACTIVITY": "アクティビティ", "Live command output": "コマンド出力", "Hide": "隠す",
        "Stop process": "処理を停止", "Clear log": "ログを消去",
        "A focused workspace for UTAU → VOCALOID conversion": "UTAUからVOCALOIDへの変換に特化したワークスペース",
        "＋   Create new project": "＋ 新しいプロジェクトを作成", "Open existing project (.hpf)": "既存のプロジェクトを開く (.hpf)",
        "Continue current project": "現在のプロジェクトを続ける", "Projects keep their own resources, output and cache.\nYour previous project will never reopen automatically.": "プロジェクトごとにリソース、出力、キャッシュを管理します。\n前回のプロジェクトが自動的に開くことはありません。",
        "Settings": "設定", "Appearance": "外観", "System": "システム", "Light": "ライト", "Dark": "ダーク",
        "Accent color": "アクセントカラー", "Custom color": "カスタムカラー", "Language": "言語",
        "Apply": "適用", "Cancel": "キャンセル", "Save": "保存", "Open": "開く", "Projects": "プロジェクト",
        "New project": "新しいプロジェクト", "Project name": "プロジェクト名", "Create project": "プロジェクトを作成",
        "Project folder: %s": "プロジェクトフォルダー: %s", "Enter a project name first.": "先にプロジェクト名を入力してください。",
        "Choose how Henkan FE should look. System follows your OS setting.": "Henkan FEの外観を選択します。「システム」はOSの設定に従います。",
        "Folders / suffixes": "フォルダー / 接尾辞", "none selected = all": "未選択の場合はすべて", "All": "すべて", "None": "なし",
        "Pitch & Append…": "ピッチと追加音源…", "Voice colours": "ボイスカラー", "Samples per unit": "単位ごとのサンプル数",
        "Convert": "変換", "Validate": "検証", "Open report": "レポートを開く", "Audio QA": "音声品質チェック",
        "Open folder": "フォルダーを開く", "Build DB": "DBを作成", "Convert + Build": "変換 + DB作成",
        "Preflight / Validate": "事前チェック / 検証", "Generate…": "生成…", "Singer Editor voice offsets": "Singer Editorの音声オフセット",
        "Pack voicebank": "音源をパッケージ化", "Open package": "パッケージを開く", "Install into": "インストール先",
        "Install": "インストール", "Uninstall": "アンインストール", "Delete singer": "シンガーを削除", "Refresh": "更新",
        "Search": "検索", "Transitions": "トランジション", "OK": "OK", "Untick all": "すべて解除",
        "Save assignments": "割り当てを保存", "Reset to automatic": "自動設定に戻す",
        "Choose a name and the appearance to use for this project.": "プロジェクト名を入力してください。外観はアプリ全体の設定で管理します。",
    },
    "id": {
        "WORKSPACE": "RUANG KERJA", "UTAU voicebank": "Voicebank UTAU", "Phonetic dictionary": "Kamus fonetik",
        "Browse…": "Jelajahi…", "Rescan": "Pindai ulang", "OTO Inspector": "Inspektur OTO",
        "ACTIVITY": "AKTIVITAS", "Live command output": "Keluaran perintah langsung", "Hide": "Sembunyikan",
        "Stop process": "Hentikan proses", "Clear log": "Hapus log",
        "A focused workspace for UTAU → VOCALOID conversion": "Ruang kerja khusus untuk konversi UTAU → VOCALOID",
        "＋   Create new project": "＋ Buat proyek baru", "Open existing project (.hpf)": "Buka proyek yang ada (.hpf)",
        "Continue current project": "Lanjutkan proyek saat ini", "Projects keep their own resources, output and cache.\nYour previous project will never reopen automatically.": "Setiap proyek memiliki resource, output, dan cache sendiri.\nProyek sebelumnya tidak akan dibuka otomatis.",
        "Settings": "Pengaturan", "Appearance": "Tampilan", "System": "Sistem", "Light": "Terang", "Dark": "Gelap",
        "Accent color": "Warna aksen", "Custom color": "Warna khusus", "Language": "Bahasa",
        "Apply": "Terapkan", "Cancel": "Batal", "Save": "Simpan", "Open": "Buka", "Projects": "Proyek",
        "New project": "Proyek baru", "Project name": "Nama proyek", "Create project": "Buat proyek",
        "Project folder: %s": "Folder proyek: %s", "Enter a project name first.": "Masukkan nama proyek terlebih dahulu.",
        "Choose how Henkan FE should look. System follows your OS setting.": "Pilih tampilan Henkan FE. Mode Sistem mengikuti pengaturan OS.",
        "Folders / suffixes": "Folder / sufiks", "none selected = all": "Tidak dipilih = semua", "All": "Semua", "None": "Tidak ada",
        "Pitch & Append…": "Pitch & Append…", "Voice colours": "Warna suara", "Samples per unit": "Sampel per unit",
        "Convert": "Konversi", "Validate": "Validasi", "Open report": "Buka laporan", "Audio QA": "Pemeriksaan audio",
        "Open folder": "Buka folder", "Build DB": "Buat DB", "Convert + Build": "Konversi + Buat DB",
        "Preflight / Validate": "Pemeriksaan awal / Validasi", "Generate…": "Buat…", "Singer Editor voice offsets": "Offset suara Singer Editor",
        "Pack voicebank": "Kemas voicebank", "Open package": "Buka paket", "Install into": "Instal ke",
        "Install": "Instal", "Uninstall": "Copot", "Delete singer": "Hapus singer", "Refresh": "Segarkan",
        "Search": "Cari", "Transitions": "Transisi", "OK": "OK", "Untick all": "Hapus semua centang",
        "Save assignments": "Simpan penetapan", "Reset to automatic": "Atur ulang otomatis",
        "Choose a name and the appearance to use for this project.": "Masukkan nama proyek. Tampilan diatur melalui pengaturan aplikasi.",
    },
    "es": {
        "WORKSPACE": "ESPACIO DE TRABAJO", "UTAU voicebank": "Banco de voz UTAU", "Phonetic dictionary": "Diccionario fonético",
        "Browse…": "Examinar…", "Rescan": "Volver a analizar", "OTO Inspector": "Inspector OTO",
        "ACTIVITY": "ACTIVIDAD", "Live command output": "Salida de comandos", "Hide": "Ocultar",
        "Stop process": "Detener proceso", "Clear log": "Borrar registro",
        "A focused workspace for UTAU → VOCALOID conversion": "Un espacio dedicado a convertir UTAU → VOCALOID",
        "＋   Create new project": "＋ Crear proyecto nuevo", "Open existing project (.hpf)": "Abrir proyecto existente (.hpf)",
        "Continue current project": "Continuar proyecto actual", "Projects keep their own resources, output and cache.\nYour previous project will never reopen automatically.": "Cada proyecto conserva sus propios recursos, resultados y caché.\nEl proyecto anterior no se abrirá automáticamente.",
        "Settings": "Ajustes", "Appearance": "Apariencia", "System": "Sistema", "Light": "Claro", "Dark": "Oscuro",
        "Accent color": "Color de énfasis", "Custom color": "Color personalizado", "Language": "Idioma",
        "Apply": "Aplicar", "Cancel": "Cancelar", "Save": "Guardar", "Open": "Abrir", "Projects": "Proyectos",
        "New project": "Nuevo proyecto", "Project name": "Nombre del proyecto", "Create project": "Crear proyecto",
        "Project folder: %s": "Carpeta del proyecto: %s", "Enter a project name first.": "Escribe primero un nombre para el proyecto.",
        "Choose how Henkan FE should look. System follows your OS setting.": "Elige la apariencia de Henkan FE. Sistema sigue la configuración del sistema operativo.",
        "Folders / suffixes": "Carpetas / sufijos", "none selected = all": "Sin selección = todos", "All": "Todos", "None": "Ninguno",
        "Pitch & Append…": "Tono y apéndices…", "Voice colours": "Colores de voz", "Samples per unit": "Muestras por unidad",
        "Convert": "Convertir", "Validate": "Validar", "Open report": "Abrir informe", "Audio QA": "Control de audio",
        "Open folder": "Abrir carpeta", "Build DB": "Crear DB", "Convert + Build": "Convertir + crear DB",
        "Preflight / Validate": "Comprobación previa / Validar", "Generate…": "Generar…", "Singer Editor voice offsets": "Desplazamientos de voz de Singer Editor",
        "Pack voicebank": "Empaquetar banco de voz", "Open package": "Abrir paquete", "Install into": "Instalar en",
        "Install": "Instalar", "Uninstall": "Desinstalar", "Delete singer": "Eliminar cantante", "Refresh": "Actualizar",
        "Search": "Buscar", "Transitions": "Transiciones", "OK": "Aceptar", "Untick all": "Desmarcar todo",
        "Save assignments": "Guardar asignaciones", "Reset to automatic": "Restablecer automático",
        "Choose a name and the appearance to use for this project.": "Escribe un nombre para el proyecto. La apariencia se configura en Ajustes.",
    },
    "zh": {
        "WORKSPACE": "工作区", "UTAU voicebank": "UTAU 音源", "Phonetic dictionary": "音标词典",
        "Browse…": "浏览…", "Rescan": "重新扫描", "OTO Inspector": "OTO 检查器",
        "ACTIVITY": "活动", "Live command output": "实时命令输出", "Hide": "隐藏",
        "Stop process": "停止进程", "Clear log": "清空日志",
        "A focused workspace for UTAU → VOCALOID conversion": "专为 UTAU → VOCALOID 转换打造的工作区",
        "＋   Create new project": "＋ 创建新项目", "Open existing project (.hpf)": "打开现有项目 (.hpf)",
        "Continue current project": "继续当前项目", "Projects keep their own resources, output and cache.\nYour previous project will never reopen automatically.": "每个项目都有独立的资源、输出和缓存。\n上次打开的项目不会自动恢复。",
        "Settings": "设置", "Appearance": "外观", "System": "跟随系统", "Light": "浅色", "Dark": "深色",
        "Accent color": "强调色", "Custom color": "自定义颜色", "Language": "语言",
        "Apply": "应用", "Cancel": "取消", "Save": "保存", "Open": "打开", "Projects": "项目",
        "New project": "新建项目", "Project name": "项目名称", "Create project": "创建项目",
        "Project folder: %s": "项目文件夹：%s", "Enter a project name first.": "请先输入项目名称。",
        "Choose how Henkan FE should look. System follows your OS setting.": "选择 Henkan FE 的外观。“跟随系统”将使用操作系统设置。",
        "Folders / suffixes": "文件夹 / 后缀", "none selected = all": "未选择 = 全部", "All": "全部", "None": "无",
        "Pitch & Append…": "音高与音色追加…", "Voice colours": "音色颜色", "Samples per unit": "每个单元的采样数",
        "Convert": "转换", "Validate": "验证", "Open report": "打开报告", "Audio QA": "音频质量检查",
        "Open folder": "打开文件夹", "Build DB": "构建数据库", "Convert + Build": "转换并构建",
        "Preflight / Validate": "预检 / 验证", "Generate…": "生成…", "Singer Editor voice offsets": "Singer Editor 音高偏移",
        "Pack voicebank": "打包音源", "Open package": "打开包", "Install into": "安装到",
        "Install": "安装", "Uninstall": "卸载", "Delete singer": "删除歌手", "Refresh": "刷新",
        "Search": "搜索", "Transitions": "过渡", "OK": "确定", "Untick all": "全部取消勾选",
        "Save assignments": "保存分配", "Reset to automatic": "重置为自动",
        "Choose a name and the appearance to use for this project.": "输入项目名称。外观请在应用设置中调整。",
    },
}

_ADDITIONAL_TRANSLATIONS = {
    "ja": {
        "✦   Quick Start": "✦ クイックスタート", "01   Convert": "01 変換", "02   Build singer DB": "02 シンガーDB作成", "03   Pack & Install": "03 パッケージとインストール", "04   V3 → V2": "04 V3 → V2", "05   PC Requirements": "05 PC要件",
        "⚙  Settings": "⚙  設定", "Henkan FE Settings": "Henkan FE 設定", "Create Henkan FE Project": "Henkan FE プロジェクトを作成",
        "Open Henkan FE Project": "Henkan FE プロジェクトを開く", "Custom accent color": "カスタムアクセントカラー",
        "Custom color…": "カスタムカラー…",
        "Application-wide preferences. These settings are not stored in .hpf projects.": "アプリ全体の設定です。.hpf プロジェクトには保存されません。",
        "Choose Light, Dark, or follow your operating system.": "ライト、ダーク、またはOSの外観設定に従うモードを選択します。",
        "Pick a preset or create your own color.": "プリセットを選択するか、独自の色を作成します。",
        "Choose the interface language.": "インターフェースの言語を選択します。",
        "Choose a color": "色を選択", "Drag the marker to choose saturation and brightness.": "マーカーをドラッグして彩度と明るさを選択します。",
        "Use color": "この色を使用", "Rose": "ローズ", "Blue": "ブルー", "Violet": "バイオレット",
        "Teal": "ティール", "Emerald": "エメラルド", "Orange": "オレンジ", "Red": "レッド", "Amber": "アンバー",
        "Choose a name for this project. Appearance is managed in app Settings.": "プロジェクト名を入力してください。外観はアプリ設定で管理します。",
        "Quick Start": "クイックスタート", "Conversion": "変換", "Build Singer DB": "シンガーDB作成",
        "Pack & Install": "パッケージとインストール", "V3 → V2": "V3 → V2", "PC Requirements": "PC要件",
        "Ready": "準備完了", "No project open": "プロジェクトが開かれていません",
    },
    "id": {
        "✦   Quick Start": "✦ Mulai Cepat", "01   Convert": "01 Konversi", "02   Build singer DB": "02 Buat DB Singer", "03   Pack & Install": "03 Kemas & Instal", "04   V3 → V2": "04 V3 → V2", "05   PC Requirements": "05 Persyaratan PC",
        "⚙  Settings": "⚙  Pengaturan", "Henkan FE Settings": "Pengaturan Henkan FE", "Create Henkan FE Project": "Buat Proyek Henkan FE",
        "Open Henkan FE Project": "Buka Proyek Henkan FE", "Custom accent color": "Warna aksen khusus",
        "Custom color…": "Warna khusus…",
        "Application-wide preferences. These settings are not stored in .hpf projects.": "Preferensi untuk seluruh aplikasi. Pengaturan ini tidak disimpan di proyek .hpf.",
        "Choose Light, Dark, or follow your operating system.": "Pilih Terang, Gelap, atau ikuti tampilan sistem operasi.",
        "Pick a preset or create your own color.": "Pilih warna prasetel atau buat warna sendiri.",
        "Choose the interface language.": "Pilih bahasa antarmuka.", "Choose a color": "Pilih warna",
        "Drag the marker to choose saturation and brightness.": "Seret penanda untuk memilih saturasi dan kecerahan.",
        "Use color": "Gunakan warna", "Rose": "Mawar", "Blue": "Biru", "Violet": "Ungu", "Teal": "Teal",
        "Emerald": "Zamrud", "Orange": "Oranye", "Red": "Merah", "Amber": "Amber",
        "Choose a name for this project. Appearance is managed in app Settings.": "Masukkan nama proyek. Tampilan diatur melalui Pengaturan aplikasi.",
        "Quick Start": "Mulai Cepat", "Conversion": "Konversi", "Build Singer DB": "Buat DB Singer",
        "Pack & Install": "Kemas & Instal", "V3 → V2": "V3 → V2", "PC Requirements": "Persyaratan PC", "Ready": "Siap",
        "No project open": "Tidak ada proyek terbuka",
    },
    "es": {
        "✦   Quick Start": "✦ Inicio rápido", "01   Convert": "01 Convertir", "02   Build singer DB": "02 Crear DB de cantante", "03   Pack & Install": "03 Empaquetar e instalar", "04   V3 → V2": "04 V3 → V2", "05   PC Requirements": "05 Requisitos del PC",
        "⚙  Settings": "⚙  Ajustes", "Henkan FE Settings": "Ajustes de Henkan FE", "Create Henkan FE Project": "Crear proyecto de Henkan FE",
        "Open Henkan FE Project": "Abrir proyecto de Henkan FE", "Custom accent color": "Color de énfasis personalizado",
        "Custom color…": "Color personalizado…",
        "Application-wide preferences. These settings are not stored in .hpf projects.": "Preferencias generales de la aplicación. No se guardan en los proyectos .hpf.",
        "Choose Light, Dark, or follow your operating system.": "Elige Claro, Oscuro o seguir la apariencia del sistema operativo.",
        "Pick a preset or create your own color.": "Elige un color predefinido o crea uno propio.",
        "Choose the interface language.": "Elige el idioma de la interfaz.", "Choose a color": "Elegir un color",
        "Drag the marker to choose saturation and brightness.": "Arrastra el marcador para elegir la saturación y el brillo.",
        "Use color": "Usar color", "Rose": "Rosa", "Blue": "Azul", "Violet": "Violeta", "Teal": "Verde azulado",
        "Emerald": "Esmeralda", "Orange": "Naranja", "Red": "Rojo", "Amber": "Ámbar",
        "Choose a name for this project. Appearance is managed in app Settings.": "Escribe un nombre para el proyecto. La apariencia se configura en Ajustes.",
        "Quick Start": "Inicio rápido", "Conversion": "Conversión", "Build Singer DB": "Crear DB de cantante",
        "Pack & Install": "Empaquetar e instalar", "V3 → V2": "V3 → V2", "PC Requirements": "Requisitos del PC", "Ready": "Listo",
        "No project open": "No hay ningún proyecto abierto",
    },
    "zh": {
        "✦   Quick Start": "✦ 快速开始", "01   Convert": "01 转换", "02   Build singer DB": "02 构建歌手数据库", "03   Pack & Install": "03 打包与安装", "04   V3 → V2": "04 V3 → V2", "05   PC Requirements": "05 电脑要求",
        "⚙  Settings": "⚙  设置", "Henkan FE Settings": "Henkan FE 设置", "Create Henkan FE Project": "创建 Henkan FE 项目",
        "Open Henkan FE Project": "打开 Henkan FE 项目", "Custom accent color": "自定义强调色",
        "Custom color…": "自定义颜色…",
        "Application-wide preferences. These settings are not stored in .hpf projects.": "应用全局偏好设置，不会保存到 .hpf 项目中。",
        "Choose Light, Dark, or follow your operating system.": "选择浅色、深色或跟随操作系统外观。",
        "Pick a preset or create your own color.": "选择预设颜色或创建自定义颜色。", "Choose the interface language.": "选择界面语言。",
        "Choose a color": "选择颜色", "Drag the marker to choose saturation and brightness.": "拖动标记以选择饱和度和亮度。",
        "Use color": "使用此颜色", "Rose": "玫瑰红", "Blue": "蓝色", "Violet": "紫色", "Teal": "蓝绿色",
        "Emerald": "祖母绿", "Orange": "橙色", "Red": "红色", "Amber": "琥珀色",
        "Choose a name for this project. Appearance is managed in app Settings.": "输入项目名称。外观请在应用设置中管理。",
        "Quick Start": "快速开始", "Conversion": "转换", "Build Singer DB": "构建歌手数据库",
        "Pack & Install": "打包与安装", "V3 → V2": "V3 → V2", "PC Requirements": "电脑要求", "Ready": "就绪",
        "No project open": "未打开项目",
    },
}
for _language, _entries in _ADDITIONAL_TRANSLATIONS.items():
    _TRANSLATIONS[_language].update(_entries)



def normalize_language(value: object, default: str = "en") -> str:
    code = str(value or "").strip().lower()
    if code in SUPPORTED_LANGUAGES:
        return code
    fallback = str(default or "en").strip().lower()
    return fallback if fallback in SUPPORTED_LANGUAGES else "en"


def translate(text: object, language: str = "en") -> object:
    if not isinstance(text, str):
        return text
    lang = normalize_language(language)
    if lang == "en":
        return text
    return _TRANSLATIONS.get(lang, {}).get(text, text)
