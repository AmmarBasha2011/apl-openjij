"""مولّد تلقائياً — مكتبة openjij لـ APL.

مكتبة openjij للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openjij، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENJIJ_FUNCS = {
    "وبينجيج_سامبلير_أساس_سا_عينة_هوبو_أساس_عينة_هوبو": "openjij.sampler.base_sa_sample_hubo.base_sample_hubo",
    "وبينجيج_سامبلير_أساس_سا_عينة_هوبو_إلى_وج_ريسبونس": "openjij.sampler.base_sa_sample_hubo.to_oj_response",
    "وبينجيج_سامبلير_ريسبونس_ريسبونس": "openjij.sampler.response.Response",
    "وبينجيج_سامبلير_سا_سامبلير_SA_سامبلير": "openjij.sampler.sa_sampler.SASampler",
    "وبينجيج_سامبلير_سا_سامبلير_SA_سامبلير_عينة": "openjij.sampler.sa_sampler.SASampler.sample",
    "وبينجيج_سامبلير_سا_سامبلير_SA_سامبلير_عينة_كويو": "openjij.sampler.sa_sampler.SASampler.sample_quio",
    "وبينجيج_سامبلير_سا_سامبلير_SA_سامبلير_عينة_هوبو": "openjij.sampler.sa_sampler.SASampler.sample_hubo",
    "وبينجيج_سامبلير_سا_سامبلير_SA_سامبلير_عينة_هويو": "openjij.sampler.sa_sampler.SASampler.sample_huio",
    "وبينجيج_سامبلير_سا_سامبلير_جيوميتريك_هوبو_بيتا_ستشيدول": "openjij.sampler.sa_sampler.geometric_hubo_beta_schedule",
    "وبينجيج_سامبلير_سا_سامبلير_جيوميتريك_يسينج_بيتا_ستشيدول": "openjij.sampler.sa_sampler.geometric_ising_beta_schedule",
    "وبينجيج_سامبلير_سامبلير_أساس_سامبلير": "openjij.sampler.sampler.BaseSampler",
    "وبينجيج_سامبلير_سامبلير_أساس_سامبلير_عينة": "openjij.sampler.sampler.BaseSampler.sample",
    "وبينجيج_سامبلير_سامبلير_أساس_سامبلير_عينة_كوبو": "openjij.sampler.sampler.BaseSampler.sample_qubo",
    "وبينجيج_سامبلير_سامبلير_أساس_سامبلير_عينة_يسينج": "openjij.sampler.sampler.BaseSampler.sample_ising",
    "وبينجيج_سامبلير_سامبلير_ميسور_وقت": "openjij.sampler.sampler.measure_time",
    "وبينجيج_سامبلير_سقا_سامبلير_SQA_سامبلير": "openjij.sampler.sqa_sampler.SQASampler",
    "وبينجيج_سامبلير_سقا_سامبلير_SQA_سامبلير_عينة": "openjij.sampler.sqa_sampler.SQASampler.sample",
    "وبينجيج_سامبلير_سقا_سامبلير_تروتير_كاوبلينج_مدى": "openjij.sampler.sqa_sampler.trotter_coupling_range",
    "وبينجيج_سامبلير_سقا_سامبلير_جيوميتريك_سقا_ستشيدول": "openjij.sampler.sqa_sampler.geometric_sqa_schedule",
    "وبينجيج_سامبلير_سقا_سامبلير_كوارتيك_يسينج_ستشيدول": "openjij.sampler.sqa_sampler.quartic_ising_schedule",
    "وبينجيج_سامبلير_سقا_سامبلير_لينير_يسينج_ستشيدول": "openjij.sampler.sqa_sampler.linear_ising_schedule",
    "وبينجيج_سامبلير_كسقا_سامبلير_CSQA_سامبلير": "openjij.sampler.csqa_sampler.CSQASampler",
    "وبينجيج_سامبلير_كسقا_سامبلير_CSQA_سامبلير_عينة_يسينج": "openjij.sampler.csqa_sampler.CSQASampler.sample_ising",
    "وبينجيج_فاريابل_نوع_كاست_فارتيب": "openjij.variable_type.cast_vartype",
    "وبينجيج_موديل_تشيميرا_موديل_تشيميرا_موديل": "openjij.model.chimera_model.ChimeraModel",
    "وبينجيج_موديل_تشيميرا_موديل_ماك_تشيميرا_موديل": "openjij.model.chimera_model.make_ChimeraModel",
    "وبينجيج_موديل_تشيميرا_موديل_ماك_تشيميرا_موديل_فروم_JSON": "openjij.model.chimera_model.make_ChimeraModel_from_JSON",
    "وبينجيج_موديل_كينج_جراف_كينج_جراف": "openjij.model.king_graph.KingGraph",
    "وبينجيج_موديل_كينج_جراف_ماك_كينج_جراف": "openjij.model.king_graph.make_KingGraph",
    "وبينجيج_موديل_كينج_جراف_ماك_كينج_جراف_فروم_JSON": "openjij.model.king_graph.make_KingGraph_from_JSON",
    "وبينجيج_موديل_موديل_بقم_فروم_كوبو": "openjij.model.model.bqm_from_qubo",
    "وبينجيج_موديل_موديل_بقم_فروم_نومبي_ماتريكس": "openjij.model.model.bqm_from_numpy_matrix",
    "وبينجيج_موديل_موديل_بقم_فروم_يسينج": "openjij.model.model.bqm_from_ising",
    "وبينجيج_موديل_موديل_بيناري_كثير_حدود_موديل": "openjij.model.model.BinaryPolynomialModel",
    "وبينجيج_موديل_موديل_بيناري_كوادراتيك_موديل": "openjij.model.model.BinaryQuadraticModel",
    "وبينجيج_موديل_موديل_ماك_بيناري_كثير_حدود_موديل": "openjij.model.model.make_BinaryPolynomialModel",
    "وبينجيج_موديل_موديل_ماك_بيناري_كثير_حدود_موديل_فروم_JSON": "openjij.model.model.make_BinaryPolynomialModel_from_JSON",
    "وبينجيج_موديل_موديل_ماك_بيناري_كثير_حدود_موديل_فروم_هوبو": "openjij.model.model.make_BinaryPolynomialModel_from_hubo",
    "وبينجيج_موديل_موديل_ماك_بيناري_كثير_حدود_موديل_فروم_هيسينج": "openjij.model.model.make_BinaryPolynomialModel_from_hising",
    "وبينجيج_موديل_موديل_ماك_بيناري_كوادراتيك_موديل": "openjij.model.model.make_BinaryQuadraticModel",
    "وبينجيج_موديل_موديل_ماك_بيناري_كوادراتيك_موديل_فروم_JSON": "openjij.model.model.make_BinaryQuadraticModel_from_JSON",
    "وبينجيج_وتيلس_بينتشمارك_ريسيدوال_ينيرجي": "openjij.utils.benchmark.residual_energy",
    "وبينجيج_وتيلس_بينتشمارك_سوكسيس_بروبابيليتي": "openjij.utils.benchmark.success_probability",
    "وبينجيج_وتيلس_بينتشمارك_سولفير_بينتشمارك": "openjij.utils.benchmark.solver_benchmark",
    "وبينجيج_وتيلس_بينتشمارك_سي_ريسيدوال_ينيرجي": "openjij.utils.benchmark.se_residual_energy",
    "وبينجيج_وتيلس_بينتشمارك_سي_سوكسيس_بروبابيليتي": "openjij.utils.benchmark.se_success_probability",
    "وبينجيج_وتيلس_بينتشمارك_سي_لوير_تس": "openjij.utils.benchmark.se_lower_tts",
    "وبينجيج_وتيلس_بينتشمارك_سي_وبير_تس": "openjij.utils.benchmark.se_upper_tts",
    "وبينجيج_وتيلس_بينتشمارك_وقت_إلى_سولوتيون": "openjij.utils.benchmark.time_to_solution",
    "وبينجيج_وتيلس_جراف_وتيلس_تشيميرا_إلى_يند": "openjij.utils.graph_utils.chimera_to_ind",
    "وبينجيج_وتيلس_جراف_وتيلس_كوبو_إلى_يسينج": "openjij.utils.graph_utils.qubo_to_ising",
    "وبينجيج_وتيلس_ريس_كونفيرتور_كونفيرت_ريسبونس": "openjij.utils.res_convertor.convert_response",
    "وبينجيج_وتيلس_كسكس_كاست_كاست_إلى_كسكس_تيمبيراتور_ستشيدول": "openjij.utils.cxx_cast.cast_to_cxx_temperature_schedule",
    "وبينجيج_وتيلس_كسكس_كاست_كاست_إلى_كسكس_حدّث_ميثود": "openjij.utils.cxx_cast.cast_to_cxx_update_method",
    "وبينجيج_وتيلس_كسكس_كاست_كاست_إلى_كسكس_عشوائي_رقم_ينجين": "openjij.utils.cxx_cast.cast_to_cxx_random_number_engine",
    "وبينجيج_وتيلس_مزخرف_ديبريكاتيد_الياس": "openjij.utils.decorator.deprecated_alias",
    "وبينجيج_وتيلس_مزخرف_ديسابليد": "openjij.utils.decorator.disabled",
    "وبينجيج_وتيلس_مزخرف_رينام_كوارجس": "openjij.utils.decorator.rename_kwargs",
}

OPENJIJ_CONSTS = {
}

IMPORT_MODULES = ['openjij', 'openjij.model.chimera_model', 'openjij.model.king_graph', 'openjij.model.model', 'openjij.sampler.base_sa_sample_hubo', 'openjij.sampler.csqa_sampler', 'openjij.sampler.response', 'openjij.sampler.sa_sampler', 'openjij.sampler.sampler', 'openjij.sampler.sqa_sampler', 'openjij.utils.benchmark', 'openjij.utils.cxx_cast', 'openjij.utils.decorator', 'openjij.utils.graph_utils', 'openjij.utils.res_convertor', 'openjij.variable_type']
IMPORT_CHECK = r"(?<![\w.])(?:openjij)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENJIJ_HELP = [
    "# openjij - مكتبة openjij للغة APL",
]

_OPENJIJ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openjij_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENJIJ_CONSTS:
        return OPENJIJ_CONSTS[word]
    if word in OPENJIJ_FUNCS:
        return OPENJIJ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENJIJ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENJIJ_TOKEN.sub(_openjij_replace, text)
