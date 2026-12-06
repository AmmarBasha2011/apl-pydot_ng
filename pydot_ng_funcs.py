"""مولّد تلقائياً — مكتبة pydot_ng لـ APL.

مكتبة pydot_ng للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydot_ng، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDOT_NG_FUNCS = {
    "بيدوت_نج_جد_جرافيز": "pydot_ng.find_graphviz",
    "بيدوت_نج_جراف": "pydot_ng.Graph",
    "بيدوت_نج_جراف_أضف_سوبجراف": "pydot_ng.Graph.add_subgraph",
    "بيدوت_نج_جراف_أضف_نود": "pydot_ng.Graph.add_node",
    "بيدوت_نج_جراف_أضف_يدج": "pydot_ng.Graph.add_edge",
    "بيدوت_نج_جراف_إلى_نص": "pydot_ng.Graph.to_string",
    "بيدوت_نج_جراف_جلب_اسم": "pydot_ng.Graph.get_name",
    "بيدوت_نج_جراف_جلب_التالي_تسلسل_رقم": "pydot_ng.Graph.get_next_sequence_number",
    "بيدوت_نج_جراف_جلب_توب_جراف_نوع": "pydot_ng.Graph.get_top_graph_type",
    "بيدوت_نج_جراف_جلب_جراف_ديفاولتس": "pydot_ng.Graph.get_graph_defaults",
    "بيدوت_نج_جراف_جلب_جراف_نوع": "pydot_ng.Graph.get_graph_type",
    "بيدوت_نج_جراف_جلب_سوبجراف": "pydot_ng.Graph.get_subgraph",
    "بيدوت_نج_جراف_جلب_سوبجراف_قائمة": "pydot_ng.Graph.get_subgraph_list",
    "بيدوت_نج_جراف_جلب_سوبجرافس": "pydot_ng.Graph.get_subgraphs",
    "بيدوت_نج_جراف_جلب_سوبريس_ديسكونيكتيد": "pydot_ng.Graph.get_suppress_disconnected",
    "بيدوت_نج_جراف_جلب_سيمبليفي": "pydot_ng.Graph.get_simplify",
    "بيدوت_نج_جراف_جلب_صارم": "pydot_ng.Graph.get_strict",
    "بيدوت_نج_جراف_جلب_نود": "pydot_ng.Graph.get_node",
    "بيدوت_نج_جراف_جلب_نود_ديفاولتس": "pydot_ng.Graph.get_node_defaults",
    "بيدوت_نج_جراف_جلب_نود_قائمة": "pydot_ng.Graph.get_node_list",
    "بيدوت_نج_جراف_جلب_نوديس": "pydot_ng.Graph.get_nodes",
    "بيدوت_نج_جراف_جلب_نوع": "pydot_ng.Graph.get_type",
    "بيدوت_نج_جراف_جلب_يدج": "pydot_ng.Graph.get_edge",
    "بيدوت_نج_جراف_جلب_يدج_ديفاولتس": "pydot_ng.Graph.get_edge_defaults",
    "بيدوت_نج_جراف_جلب_يدج_قائمة": "pydot_ng.Graph.get_edge_list",
    "بيدوت_نج_جراف_جلب_يدجيس": "pydot_ng.Graph.get_edges",
    "بيدوت_نج_جراف_ديل_نود": "pydot_ng.Graph.del_node",
    "بيدوت_نج_جراف_ديل_يدج": "pydot_ng.Graph.del_edge",
    "بيدوت_نج_جراف_ضبط_اسم": "pydot_ng.Graph.set_name",
    "بيدوت_نج_جراف_ضبط_بارينت_جراف": "pydot_ng.Graph.set_parent_graph",
    "بيدوت_نج_جراف_ضبط_جراف_ديفاولتس": "pydot_ng.Graph.set_graph_defaults",
    "بيدوت_نج_جراف_ضبط_سوبريس_ديسكونيكتيد": "pydot_ng.Graph.set_suppress_disconnected",
    "بيدوت_نج_جراف_ضبط_سيمبليفي": "pydot_ng.Graph.set_simplify",
    "بيدوت_نج_جراف_ضبط_صارم": "pydot_ng.Graph.set_strict",
    "بيدوت_نج_جراف_ضبط_نود_ديفاولتس": "pydot_ng.Graph.set_node_defaults",
    "بيدوت_نج_جراف_ضبط_نوع": "pydot_ng.Graph.set_type",
    "بيدوت_نج_جراف_ضبط_يدج_ديفاولتس": "pydot_ng.Graph.set_edge_defaults",
    "بيدوت_نج_جراف_فروم_ادجاسينسي_ماتريكس": "pydot_ng.graph_from_adjacency_matrix",
    "بيدوت_نج_جراف_فروم_دوت_بيانات": "pydot_ng.graph_from_dot_data",
    "بيدوت_نج_جراف_فروم_دوت_ملف": "pydot_ng.graph_from_dot_file",
    "بيدوت_نج_جراف_فروم_يدجيس": "pydot_ng.graph_from_edges",
    "بيدوت_نج_جراف_فروم_ينسيدينك_ماتريكس": "pydot_ng.graph_from_incidence_matrix",
    "بيدوت_نج_جلب_فوبج": "pydot_ng.get_fobj",
    "بيدوت_نج_خطأ": "pydot_ng.Error",
    "بيدوت_نج_دوت": "pydot_ng.Dot",
    "بيدوت_نج_دوت_إنشاء": "pydot_ng.Dot.create",
    "بيدوت_نج_دوت_اكتب": "pydot_ng.Dot.write",
    "بيدوت_نج_دوت_ضبط_بروج": "pydot_ng.Dot.set_prog",
    "بيدوت_نج_دوت_ضبط_جرافيز_يكسيكوتابليس": "pydot_ng.Dot.set_graphviz_executables",
    "بيدوت_نج_دوت_ضبط_شاب_فيليس": "pydot_ng.Dot.set_shape_files",
    "بيدوت_نج_سوبجراف": "pydot_ng.Subgraph",
    "بيدوت_نج_فروزينديكت": "pydot_ng.frozendict",
    "بيدوت_نج_كلوستير": "pydot_ng.Cluster",
    "بيدوت_نج_كوت_يف_نيسيساري": "pydot_ng.quote_if_necessary",
    "بيدوت_نج_كومون": "pydot_ng.Common",
    "بيدوت_نج_كومون_إنشاء_اتريبوت_ميثودس": "pydot_ng.Common.create_attribute_methods",
    "بيدوت_نج_كومون_جلب": "pydot_ng.Common.get",
    "بيدوت_نج_كومون_جلب_اتريبوتيس": "pydot_ng.Common.get_attributes",
    "بيدوت_نج_كومون_جلب_بارينت_جراف": "pydot_ng.Common.get_parent_graph",
    "بيدوت_نج_كومون_جلب_تسلسل": "pydot_ng.Common.get_sequence",
    "بيدوت_نج_كومون_ضبط": "pydot_ng.Common.set",
    "بيدوت_نج_كومون_ضبط_بارينت_جراف": "pydot_ng.Common.set_parent_graph",
    "بيدوت_نج_كومون_ضبط_تسلسل": "pydot_ng.Common.set_sequence",
    "بيدوت_نج_نود": "pydot_ng.Node",
    "بيدوت_نج_نود_أضف_ستيل": "pydot_ng.Node.add_style",
    "بيدوت_نج_نود_إلى_نص": "pydot_ng.Node.to_string",
    "بيدوت_نج_نود_جلب_اسم": "pydot_ng.Node.get_name",
    "بيدوت_نج_نود_جلب_بورت": "pydot_ng.Node.get_port",
    "بيدوت_نج_نود_ضبط_اسم": "pydot_ng.Node.set_name",
    "بيدوت_نج_نيدس_كوتيس": "pydot_ng.needs_quotes",
    "بيدوت_نج_هل_نص_ليك": "pydot_ng.is_string_like",
    "بيدوت_نج_يدج": "pydot_ng.Edge",
    "بيدوت_نج_يدج_إلى_نص": "pydot_ng.Edge.to_string",
    "بيدوت_نج_يدج_بارس_نود_ريف": "pydot_ng.Edge.parse_node_ref",
    "بيدوت_نج_يدج_جلب_ديستيناتيون": "pydot_ng.Edge.get_destination",
    "بيدوت_نج_يدج_جلب_ساورك": "pydot_ng.Edge.get_source",
    "بيدوت_نج_ينفوكاتيون_استثناء": "pydot_ng.InvocationException",
}

PYDOT_NG_CONSTS = {
    "بيدوت_نج_NULL_SEP": "pydot_ng.NULL_SEP",
    "بيدوت_نج_PY3": "pydot_ng.PY3",
}

IMPORT_MODULES = ['pydot_ng']
IMPORT_CHECK = r"(?<![\w.])(?:pydot_ng)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDOT_NG_HELP = [
    "# pydot_ng - مكتبة pydot_ng للغة APL",
]

_PYDOT_NG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydot_ng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDOT_NG_CONSTS:
        return PYDOT_NG_CONSTS[word]
    if word in PYDOT_NG_FUNCS:
        return PYDOT_NG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDOT_NG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDOT_NG_TOKEN.sub(_pydot_ng_replace, text)
