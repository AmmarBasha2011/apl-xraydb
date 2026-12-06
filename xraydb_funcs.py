"""مولّد تلقائياً — مكتبة xraydb لـ APL.

مكتبة xraydb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xraydb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XRAYDB_FUNCS = {
    "كسريدب_تشيمبارسير_تشيم_فورمولا_بارسير": "xraydb.chemparser.ChemFormulaParser",
    "كسريدب_تشيمبارسير_تشيم_فورمولا_بارسير_بارس": "xraydb.chemparser.ChemFormulaParser.parse",
    "كسريدب_تشيمبارسير_تشيم_فورمولا_بارسير_بارس_تسلسل": "xraydb.chemparser.ChemFormulaParser.parse_sequence",
    "كسريدب_تشيمبارسير_تشيمبارس": "xraydb.chemparser.chemparse",
    "كسريدب_تشيمبارسير_توكينيزير": "xraydb.chemparser.Tokenizer",
    "كسريدب_تشيمبارسير_توكينيزير_جيتوكين": "xraydb.chemparser.Tokenizer.gettoken",
    "كسريدب_تشيمبارسير_توكينيزير_خطأ": "xraydb.chemparser.Tokenizer.error",
    "كسريدب_تشيمبارسير_فاليدات_فورمولا": "xraydb.chemparser.validate_formula",
    "كسريدب_تشيمبارسير_يليمينت": "xraydb.chemparser.Element",
    "كسريدب_تشيمبارسير_يليمينت_أضف": "xraydb.chemparser.Element.add",
    "كسريدب_تشيمبارسير_يليمينت_تسلسل": "xraydb.chemparser.ElementSequence",
    "كسريدب_تشيمبارسير_يليمينت_تسلسل_أضف": "xraydb.chemparser.ElementSequence.add",
    "كسريدب_تشيمبارسير_يليمينت_تسلسل_ألحق": "xraydb.chemparser.ElementSequence.append",
    "كسريدب_تشيمبارسير_يليمينت_تسلسل_ضبط_عدد": "xraydb.chemparser.ElementSequence.set_count",
    "كسريدب_كسري_اتوميك_اسم": "xraydb.xray.atomic_name",
    "كسريدب_كسري_اتوميك_دينسيتي": "xraydb.xray.atomic_density",
    "كسريدب_كسري_اتوميك_رقم": "xraydb.xray.atomic_number",
    "كسريدب_كسري_اتوميك_سيمبول": "xraydb.xray.atomic_symbol",
    "كسريدب_كسري_اتوميك_ماس": "xraydb.xray.atomic_mass",
    "كسريدب_كسري_ترانسميسيون_عينة": "xraydb.xray.TransmissionSample",
    "كسريدب_كسري_ترانسميسيون_عينة_2": "xraydb.xray.transmission_sample",
    "كسريدب_كسري_تشانتلير_بيانات": "xraydb.xray.chantler_data",
    "كسريدب_كسري_تشانتلير_ينيرجيس": "xraydb.xray.chantler_energies",
    "كسريدب_كسري_جلب_كسريدب": "xraydb.xray.get_xraydb",
    "كسريدب_كسري_جويس_يدج": "xraydb.xray.guess_edge",
    "كسريدب_كسري_داروين_ويدث": "xraydb.xray.DarwinWidth",
    "كسريدب_كسري_داروين_ويدث_2": "xraydb.xray.darwin_width",
    "كسريدب_كسري_ديناميكال_ثيتا_وفسيت": "xraydb.xray.dynamical_theta_offset",
    "كسريدب_كسري_سكاتيرير": "xraydb.xray.Scatterer",
    "كسريدب_كسري_ف_0": "xraydb.xray.f0",
    "كسريدب_كسري_ف_0_يونس": "xraydb.xray.f0_ions",
    "كسريدب_كسري_ف_1_تشانتلير": "xraydb.xray.f1_chantler",
    "كسريدب_كسري_ف_2_تشانتلير": "xraydb.xray.f2_chantler",
    "كسريدب_كسري_فلور_يلد": "xraydb.xray.fluor_yield",
    "كسريدب_كسري_فورمولا_إلى_ماس_فراكس": "xraydb.xray.formula_to_mass_fracs",
    "كسريدب_كسري_ك_بروبابيليتي": "xraydb.xray.ck_probability",
    "كسريدب_كسري_كسري_أسطر": "xraydb.xray.xray_lines",
    "كسريدب_كسري_كسري_سطر": "xraydb.xray.xray_line",
    "كسريدب_كسري_كسري_فرق_بيتا": "xraydb.xray.xray_delta_beta",
    "كسريدب_كسري_كسري_يدج": "xraydb.xray.xray_edge",
    "كسريدب_كسري_كسري_يدجيس": "xraydb.xray.xray_edges",
    "كسريدب_كسري_كوتيد_ريفليكتيفيتي": "xraydb.xray.coated_reflectivity",
    "كسريدب_كسري_كور_ويدث": "xraydb.xray.core_width",
    "كسريدب_كسري_كوهيرينت_كروس_سيكتيون_يلام": "xraydb.xray.coherent_cross_section_elam",
    "كسريدب_كسري_ماس_فراكس_إلى_مولار_فراكس": "xraydb.xray.mass_fracs_to_molar_fracs",
    "كسريدب_كسري_مو_تشانتلير": "xraydb.xray.mu_chantler",
    "كسريدب_كسري_مو_يلام": "xraydb.xray.mu_elam",
    "كسريدب_كسري_مولتيلير_ريفليكتيفيتي": "xraydb.xray.multilayer_reflectivity",
    "كسريدب_كسري_ميرور_ريفليكتيفيتي": "xraydb.xray.mirror_reflectivity",
    "كسريدب_كسري_ينكوهيرينت_كروس_سيكتيون_يلام": "xraydb.xray.incoherent_cross_section_elam",
    "كسريدب_كسري_يونتشامبير_فلوكسيس": "xraydb.xray.ionchamber_fluxes",
    "كسريدب_كسري_يونيزاتيون_بوتينتيال": "xraydb.xray.ionization_potential",
    "كسريدب_كسريدب_ريدونلي_فلوش": "xraydb.xraydb.readonly_flush",
    "كسريدب_كسريدب_كسري_DB": "xraydb.xraydb.XrayDB",
    "كسريدب_كسريدب_كسري_DB_أغلق": "xraydb.xraydb.XrayDB.close",
    "كسريدب_كسريدب_كسري_DB_اتوميك_اسم": "xraydb.xraydb.XrayDB.atomic_name",
    "كسريدب_كسريدب_كسري_DB_اتوميك_رقم": "xraydb.xraydb.XrayDB.atomic_number",
    "كسريدب_كسريدب_كسري_DB_تشانتلير_ينيرجيس": "xraydb.xraydb.XrayDB.chantler_energies",
    "كسريدب_كسريدب_كسري_DB_جلب_ذاكرة_مؤقتة": "xraydb.xraydb.XrayDB.get_cache",
    "كسريدب_كسريدب_كسري_DB_جلب_فيرسيون": "xraydb.xraydb.XrayDB.get_version",
    "كسريدب_كسريدب_كسري_DB_دينسيتي": "xraydb.xraydb.XrayDB.density",
    "كسريدب_كسريدب_كسري_DB_سيمبول": "xraydb.xraydb.XrayDB.symbol",
    "كسريدب_كسريدب_كسري_DB_ف_0": "xraydb.xraydb.XrayDB.f0",
    "كسريدب_كسريدب_كسري_DB_ف_0_يونس": "xraydb.xraydb.XrayDB.f0_ions",
    "كسريدب_كسريدب_كسري_DB_ف_1_تشانتلير": "xraydb.xraydb.XrayDB.f1_chantler",
    "كسريدب_كسريدب_كسري_DB_ف_2_تشانتلير": "xraydb.xraydb.XrayDB.f2_chantler",
    "كسريدب_كسريدب_كسري_DB_فيرسيون_نص": "xraydb.xraydb.XrayDB.version_string",
    "كسريدب_كسريدب_كسري_DB_ك_بروبابيليتي": "xraydb.xraydb.XrayDB.ck_probability",
    "كسريدب_كسريدب_كسري_DB_كروس_سيكتيون_يلام": "xraydb.xraydb.XrayDB.cross_section_elam",
    "كسريدب_كسريدب_كسري_DB_كسري_أسطر": "xraydb.xraydb.XrayDB.xray_lines",
    "كسريدب_كسريدب_كسري_DB_كسري_سطر_سترينجثس": "xraydb.xraydb.XrayDB.xray_line_strengths",
    "كسريدب_كسريدب_كسري_DB_كسري_يدج": "xraydb.xraydb.XrayDB.xray_edge",
    "كسريدب_كسريدب_كسري_DB_كسري_يدجيس": "xraydb.xraydb.XrayDB.xray_edges",
    "كسريدب_كسريدب_كسري_DB_كوريهول_ويدث": "xraydb.xraydb.XrayDB.corehole_width",
    "كسريدب_كسريدب_كسري_DB_كومبتون_ينيرجيس": "xraydb.xraydb.XrayDB.compton_energies",
    "كسريدب_كسريدب_كسري_DB_كوهيرينت_كروس_سيكتيون_يلام": "xraydb.xraydb.XrayDB.coherent_cross_section_elam",
    "كسريدب_كسريدب_كسري_DB_كويري": "xraydb.xraydb.XrayDB.query",
    "كسريدب_كسريدب_كسري_DB_مو_تشانتلير": "xraydb.xraydb.XrayDB.mu_chantler",
    "كسريدب_كسريدب_كسري_DB_مو_يلام": "xraydb.xraydb.XrayDB.mu_elam",
    "كسريدب_كسريدب_كسري_DB_مولار_ماس": "xraydb.xraydb.XrayDB.molar_mass",
    "كسريدب_كسريدب_كسري_DB_ينكوهيرينت_كروس_سيكتيون_يلام": "xraydb.xraydb.XrayDB.incoherent_cross_section_elam",
    "كسريدب_كسريدب_كسري_DB_يونيزاتيون_بوتينتيال": "xraydb.xraydb.XrayDB.ionization_potential",
    "كسريدب_كسريدب_كسري_سطر": "xraydb.xraydb.XrayLine",
    "كسريدب_كسريدب_كسري_يدج": "xraydb.xraydb.XrayEdge",
    "كسريدب_كسريدب_كومبتون_ينيرجيس": "xraydb.xraydb.ComptonEnergies",
    "كسريدب_كسريدب_ماك_ينجين": "xraydb.xraydb.make_engine",
    "كسريدب_كسريدب_ونباك_جسون_فقط": "xraydb.xraydb.unpack_json_only",
    "كسريدب_كسريدب_ونباك_كومبريسيد": "xraydb.xraydb.unpack_compressed",
    "كسريدب_كسريدب_يسكسري_DB": "xraydb.xraydb.isxrayDB",
    "كسريدب_كسريدب_يليمينت_بيانات": "xraydb.xraydb.ElementData",
    "كسريدب_ماتيريالس_أضف_ماتيريال": "xraydb.materials.add_material",
    "كسريدب_ماتيريالس_جد_ماتيريال": "xraydb.materials.find_material",
    "كسريدب_ماتيريالس_جلب_ماتيريال": "xraydb.materials.get_material",
    "كسريدب_ماتيريالس_جلب_ماتيريالس": "xraydb.materials.get_materials",
    "كسريدب_ماتيريالس_جلب_وسير_ماتيريالسفيل": "xraydb.materials.get_user_materialsfile",
    "كسريدب_ماتيريالس_ماتيريال": "xraydb.materials.Material",
    "كسريدب_ماتيريالس_ماتيريال_مو": "xraydb.materials.material_mu",
    "كسريدب_ماتيريالس_ماتيريال_مو_كومبونينتس": "xraydb.materials.material_mu_components",
    "كسريدب_وتيلس_اس_نداري": "xraydb.utils.as_ndarray",
    "كسريدب_وتيلس_فهرس_نيريست": "xraydb.utils.index_nearest",
    "كسريدب_وتيلس_يلام_سبلين": "xraydb.utils.elam_spline",
}

XRAYDB_CONSTS = {
    "كسريدب_تشيمبارسير_EOS": "xraydb.chemparser.EOS",
    "كسريدب_تشيمبارسير_NAME": "xraydb.chemparser.NAME",
    "كسريدب_تشيمبارسير_NUM": "xraydb.chemparser.NUM",
    "كسريدب_تشيمبارسير_بادسيم": "xraydb.chemparser.BADSYM",
    "كسريدب_تشيمبارسير_ربارين": "xraydb.chemparser.RPAREN",
    "كسريدب_تشيمبارسير_لبارين": "xraydb.chemparser.LPAREN",
    "كسريدب_كسري_R0": "xraydb.xray.R0",
    "كسريدب_كسري_R_يليكترون_CM": "xraydb.xray.R_ELECTRON_CM",
    "كسريدب_كسري_افوجادرو": "xraydb.xray.AVOGADRO",
    "كسريدب_كسري_بلانك_HC": "xraydb.xray.PLANCK_HC",
    "كسريدب_كسري_قتشارج": "xraydb.xray.QCHARGE",
    "كسريدب_وتيلس_E_MASS": "xraydb.utils.E_MASS",
    "كسريدب_وتيلس_R_يليكترون_CM": "xraydb.utils.R_ELECTRON_CM",
    "كسريدب_وتيلس_افوجادرو": "xraydb.utils.AVOGADRO",
    "كسريدب_وتيلس_بلانك_HC": "xraydb.utils.PLANCK_HC",
    "كسريدب_وتيلس_قتشارج": "xraydb.utils.QCHARGE",
}

IMPORT_MODULES = ['xraydb', 'xraydb.chemparser', 'xraydb.materials', 'xraydb.utils', 'xraydb.xray', 'xraydb.xraydb']
IMPORT_CHECK = r"(?<![\w.])(?:xraydb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XRAYDB_HELP = [
    "# xraydb - مكتبة xraydb للغة APL",
]

_XRAYDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xraydb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XRAYDB_CONSTS:
        return XRAYDB_CONSTS[word]
    if word in XRAYDB_FUNCS:
        return XRAYDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XRAYDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XRAYDB_TOKEN.sub(_xraydb_replace, text)
