from pathlib import Path
import sys, types, ast, fnmatch, re, logging, json, hashlib
from dataclasses import dataclass, field
from typing import Any, Optional, Callable, Iterator
# Only use the reviewed v1.1.2 files. Normalize CRLF before checking.
if len(sys.argv) != 2 or not __debug__:
    raise SystemExit("Use python -I probe06.py <Hermes-v1.1.2-directory>")
root = Path(sys.argv[1])
expected = {
    "gateway/approval_actor.py": "753052fa6511546cd35da4ed0b46514ad9cea4abf6c2a278d530e60876bb5a77",
    "gateway/slash_access.py": "23c999b7063a63eaf52de85ac82a2da7d245fd3eedfcad1fdaa05dd26db91a17",
    "approval/tool_policy.py": "81f86d6693a7ea809406239ec6617a18e7906814549af48e633e0e3ff9730727",
}

def extract(file, names, constants=False):
    source = (root / file).read_text(encoding="utf8")
    if hashlib.sha256(source.encode()).hexdigest() != expected[file]:
        raise SystemExit(f"Unexpected source version in {file}")
    tree = ast.parse(source)
    tree.body=[n for n in tree.body if (isinstance(n,(ast.ClassDef,ast.FunctionDef)) and n.name in names.split()) or (constants and isinstance(n,ast.Assign) and getattr(n.targets[0],"id","").startswith("_"))]
    exec(compile(tree,str(file),"exec"),globals())
extract("approval/tool_policy.py","ToolPolicyUnavailable ToolRule _send_message_action _arg_texts _nested_texts _string_texts _without_cfws _parse_rule _policy_rules evaluate_tool_policy _invocation_digest",True)
class FailedConfigRead: pass
approval_context=types.SimpleNamespace(_get_approval_config=lambda:{"tools":rules})
args=dict(path="auth-task.md",old_string="Friday",new_string="Saturday")
for rules,tool,want in [({},'patch',None),({'patch':'ask'},'patch','ask'),({'patch':'ask'},'write_file',None),({'patch':'ask','patch(path=auth-task.md)':'deny'},'patch','deny'),({'patch':'allow','p*':'ask'},'patch','ask')]:
    got=evaluate_tool_policy(tool,args if tool=='patch' else dict(path=args['path'],content='Saturday'))[0]
    print(rules,tool,got)
    assert got==want
assert _invocation_digest('patch',args)!=_invocation_digest('patch',dict(args,new_string="Sunday"))
print('changed arguments: different key')
extract('gateway/slash_access.py','SlashAccessPolicy _coerce_id_list _coerce_list policy_for_chat_type')
sys.modules['gateway.slash_access']=types.SimpleNamespace(SlashAccessPolicy=SlashAccessPolicy,_coerce_id_list=_coerce_id_list,policy_for_chat_type=policy_for_chat_type)
extract('gateway/approval_actor.py','may_answer _refusal',True)
for ids,only,want in [(['*'],False,'1111'),([],False,'1001'),(['C'],False,'1011'),(['C'],True,'0011')]:
    auth=dict(requester_id='A',approvers=ids,approvers_only=only)
    got=''.join(str(int(may_answer(auth,i,admin_ids=['D'],commands=('approve',)))) for i in 'ABCD')
    print(ids,only,got)
    assert got==want
assert may_answer(auth,'B',admin_ids=['D'],commands=('deny',))
print('B can deny in strict case')
