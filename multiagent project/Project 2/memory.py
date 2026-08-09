import os
import sqlite3

from langgraph.checkpoint.sqlite import SqliteSaver


def get_memory():

    current_dir = os.path.dirname(os.path.abspath(__file__))
    conn = sqlite3.connect(
        os.path.join(current_dir, "agent_memory.db"),
        check_same_thread=False
    )

    return SqliteSaver(conn)