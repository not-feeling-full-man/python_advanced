"""
Помимо того чтобы логи писать, нужно их ещё и уметь читать,
иначе мы будем как в известном анекдоте, писателями, а не читателями.

Для вас мы написали простую функцию обхода binary tree по уровням.
Также в репозитории есть файл с логами, написанными этой программой.

Напишите функцию restore_tree, которая принимает на вход путь до файла с логами
    и восстанавливать исходное BinaryTree.

Функция должна возвращать корень восстановленного дерева

def restore_tree(path_to_log_file: str) -> BinaryTreeNode:
    pass

Примечание: гарантируется, что все значения, хранящиеся в бинарном дереве уникальны
"""
from pathlib import Path
import re
import itertools
import logging
import random
from collections import deque
from dataclasses import dataclass
from typing import Optional, List, Dict, Any
from logger import c_logger
from graphviz import Digraph

logger = logging.getLogger("tree_walk")


@dataclass
class BinaryTreeNode:
    val: int
    left: Optional["BinaryTreeNode"] = None
    right: Optional["BinaryTreeNode"] = None

    def __repr__(self):
        return f"<BinaryTreeNode[{self.val}]>"


class LogFiles:

    def __init__(self, log_name_mask: str):
        self.__log_name_mask: str = log_name_mask
        self.__files_list: Optional[List[Path]] = []
        self.all_nodes_dict: Optional[Dict[Any, Any]] = {}

    def get_files(self):
        """ Prepare list of log files according to mask """
        for file in Path().glob(self.__log_name_mask):
            self.__files_list.append(file)

    @staticmethod
    def __read_node_number(line: str) -> int:
        """ Read Node number from string BinaryTreeNode[] and return it as integer"""
        pattern = r"BinaryTreeNode\[(\d+)\]"
        z_node_number = re.search(pattern, line)
        if z_node_number and z_node_number.group(1).isdigit():
            c_logger.debug(f'line {line}. Found node number {z_node_number.group(1)}')
            return int(z_node_number.group(1))
        else:
            c_logger.error(f'Can`t extract Node number from line {line}')
            return -1

    @staticmethod
    def __log_file_process(zfile: Path) -> Optional[dict]:
        """
        Load and process log file to dictionary
        :param zfile: log file name
        :return: dictionary with all nodes from log file
        """
        #read from file to memory
        try:
            with open(zfile, 'r') as f:
                zdata = f.readlines()
        except OSError as exc:
            c_logger.error(f'OS error for file {zfile}: {exc}')
            return None
        except Exception as exc:
            c_logger.error(f'Unexpected error for file {zfile}: {exc}')
            return None
        else:
            c_logger.debug(f'File {zfile} read successfully')

        z_log_data: Dict[int: List[int, int]] = {}

        pattern: str = r"<BinaryTreeNode\[\d+\]>"
        line_number: int = 1

        for line in zdata:
            # get list of nodes in line
            z_list_nodes_in_line: List[str] = re.findall(pattern, line)
            c_logger.debug(f'Line number {line_number}. Line: {line.strip()}. Nodes: {z_list_nodes_in_line}')

            # if no node info in line. Skip line
            if len(z_list_nodes_in_line) == 0:
                line_number += 1
                c_logger.debug(f'Line {line_number} no data to process')
                continue

            # Read node(s) number from line
            z_nodes_numbers: List[int] = list(map(lambda x: LogFiles.__read_node_number(x), z_list_nodes_in_line))
            c_logger.debug(f'Nodes numbers: {z_nodes_numbers}')

            # if one of nodes has wrong format/number -> could not process log file. Skip log file
            if -1 in z_nodes_numbers:  # error in node number
                c_logger.error(f'File {zfile}, line {line_number}. Error read node number. Can`t process log file.')
                return None

            if len(z_nodes_numbers) == 1:  # one node info in line ==> Visiting
                z_log_data[z_nodes_numbers[0]] = [None, None]
                c_logger.debug(f'New data in nodes Dict: {z_nodes_numbers[0]} : [None, None]. ==> Visiting.')
                line_number += 1
            elif len(z_nodes_numbers) == 2:  # two nodes info in line ==> head Node + left or right
                if 'left'.lower() in line.lower():
                    c_logger.debug(f'Node {z_nodes_numbers}. log_data: {z_log_data}')
                    z_log_data[z_nodes_numbers[0]][0] = z_nodes_numbers[1]
                if 'right' in line:
                    c_logger.debug(f'Node {z_nodes_numbers}. log_data: {z_log_data}')
                    z_log_data[z_nodes_numbers[0]][1] = z_nodes_numbers[1]

                c_logger.debug(f'New data in nodes Dict: {z_nodes_numbers[0]}:'
                               f' [{z_log_data[z_nodes_numbers[0]][0]}, {z_log_data[z_nodes_numbers[0]][1]}].')
                line_number += 1


        return z_log_data


    def process_all_log_files(self):
        log_file_id: int = 1

        for z_file in self.__files_list:
            z_log_data = self.__log_file_process(z_file)
            if not z_log_data:
                c_logger.error(f'Couldn`t process file {z_file}. Skip.')
                continue

            c_logger.info(f'File {z_file} processed')
            for k, v in z_log_data.items():
                c_logger.info(f'{k}: {v}')

            # get root value -> value will be in keys of dict but not in values
            z_parents_set: set = set(z_log_data.keys())
            z_children_set: set = set(v for zlist in z_log_data.values() for v in zlist)
            root_value: int = list(z_parents_set.difference(z_children_set))[0]
            c_logger.debug(f'Root value: {root_value}')

            z_node: BinaryTreeNode = LogFiles.tree_compose(z_log_data, root_value)


            # Optional!!! Just for nice view
            # BinaryTree Visualization at {log_file_name}_visual
            picture_file_name: str = str(z_file.stem) + '_visual'
            visualize_binary_tree(root=z_node, log_file_name=picture_file_name)

            # Save all processed data in LogFile class dictionary
            self.all_nodes_dict[log_file_id] = {'Log file name': z_file,
                                                'Reconstructed Dictionary': z_log_data,
                                                'Root value':root_value,
                                                'Picture file name': picture_file_name}
            log_file_id += 1


    @staticmethod
    def tree_compose(dict_tree: dict, key: int) -> Optional[BinaryTreeNode]:
        c_logger.debug(f'Dict_tree: {dict_tree}, Key {key}')

        c_logger.debug(f'Dict: {key}:{dict_tree[key]}')
        z_val = key
        if dict_tree[key][0] is not None:
            z_left = LogFiles.tree_compose(dict_tree, dict_tree[key][0])
        else:
            z_left = None

        if dict_tree[key][1] is not None:
            z_right = LogFiles.tree_compose(dict_tree, dict_tree[key][1])
        else:
            z_right = None

        c_logger.debug(f'val = {z_val}, left={z_left}, right={z_right}')

        z_node: BinaryTreeNode = BinaryTreeNode(val=z_val,
                                                left=z_left,
                                                right=z_right)

        c_logger.debug(f'Node {z_node}. Key: {z_node.val}. Left: {z_node.left}. Right: {z_node.right}')
        return z_node


def walk(root: BinaryTreeNode):
    queue = deque([root])

    while queue:
        node = queue.popleft()

        logger.info(f"Visiting {node!r}")

        if node.left:
            logger.debug(
                f"{node!r} left is not empty. Adding {node.left!r} to the queue"
            )
            queue.append(node.left)

        if node.right:
            logger.debug(
                f"{node!r} right is not empty. Adding {node.right!r} to the queue"
            )
            queue.append(node.right)


counter = itertools.count(random.randint(1, 10 ** 6))


def get_tree(max_depth: int, level: int = 1) -> Optional[BinaryTreeNode]:
    if max_depth == 0:
        return None

    node_left = get_tree(max_depth - 1, level=level + 1)
    node_right = get_tree(max_depth - 1, level=level + 1)
    node = BinaryTreeNode(val=next(counter), left=node_left, right=node_right)

    return node


def visualize_binary_tree(root, log_file_name: str):
    dot = Digraph(comment='Binary Tree')

    # Add nodes to the graph
    def add_nodes(node):
        if node:
            dot.node(str(node.val)) # Add node with its data as label
            if node.left:
                dot.edge(str(node.val), str(node.left.val)) # Add edge to left child
                add_nodes(node.left)
            if node.right:
                dot.edge(str(node.val), str(node.right.val)) # Add edge to right child
                add_nodes(node.right)

    add_nodes(root)
    dot.render(filename=log_file_name, view=True, format='png') # Render and open the image


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(levelname)s:%(message)s",
        filename="walk_log_5.txt",
    )

    root = get_tree(7)
    walk(root=root)

    zl1 = LogFiles('walk_log_*.txt')
    zl1.get_files()
    zl1.process_all_log_files()
