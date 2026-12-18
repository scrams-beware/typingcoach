# === Stage 46: Подкоманды изменения ===
# Project: TypingCoach
parser.add_argument("--edit", nargs="+", metavar=("NAME", "LAYOUT", "LENGTH", "DIFFICULTY"),
                    help="edit an existing exercise")
parser.add_argument("--delete", metavar="NAME", help="delete an existing exercise")
parser.add_argument("--report", metavar="NAME", help="report progress for an exercise")
