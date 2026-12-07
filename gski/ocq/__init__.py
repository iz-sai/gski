from gski.oc_lib.api import DEFAULT_PORT
from gski.ocq.cmds import cmd_abort, cmd_ls, cmd_send, cmd_serve, cmd_show, cmd_spawn


def register(subparsers):
    p = subparsers.add_parser("ocq", help="orchestrate opencode worker sessions")
    sub = p.add_subparsers(dest="ocq_cmd", required=True)

    s = sub.add_parser(
        "spawn",
        usage="gski ocq spawn <run> [--id ID] [--agent worker|builder] [--model M] [--allow RULE]... <<'EOF'",
        help="start a worker task from stdin; notifies automatically on completion",
    )
    s.add_argument("run")
    s.add_argument("--id", help="explicit task id (default: next 0001, 0002, ...)")
    s.add_argument("--agent", help="worker (default) or builder")
    s.add_argument("--model", help="provider/model")
    s.add_argument("--allow", action="append", help="extra allow rule, e.g. 'shell:ssh *'")
    s.set_defaults(func=cmd_spawn)

    s = sub.add_parser("ls", help="list runs, or tasks and results in <run>")
    s.add_argument("run", nargs="?")
    s.add_argument("--status", nargs="+")
    s.set_defaults(func=cmd_ls)

    s = sub.add_parser("show", help="show task details, result, and worker's last reply")
    s.add_argument("run")
    s.add_argument("id")
    s.add_argument("--chars", type=int, default=4000)
    s.set_defaults(func=cmd_show)

    s = sub.add_parser(
        "send",
        usage="gski ocq send (<run> <id> | ..) [--queue] [--allow RULE]... <<'EOF'",
        help="message/reopen a worker (<run> <id>) or message parent orchestrator (..) from stdin",
    )
    s.add_argument("first", metavar="RUN_OR_PARENT", help="<run> or ..")
    s.add_argument("second", nargs="?", metavar="ID", help="<id> when sending to <run> <id>")
    s.add_argument("--queue", action="store_true", help="deliver after current turn instead of steering")
    s.add_argument("--allow", action="append", help="grant additional allow rule to the worker session")
    s.set_defaults(func=cmd_send)

    s = sub.add_parser("abort", help="abort running worker(s) (all if no ids) -> failed")
    s.add_argument("run")
    s.add_argument("ids", nargs="*")
    s.set_defaults(func=cmd_abort)

    s = sub.add_parser("serve", help="optional: run a standalone opencode server")
    s.add_argument("--port", type=int, default=DEFAULT_PORT)
    s.set_defaults(func=cmd_serve)
