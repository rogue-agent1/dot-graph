#!/usr/bin/env python3
"""DOT graph language generator for Graphviz."""
import sys, json

class Graph:
    def __init__(self, name='G', directed=True):
        self.name = name; self.directed = directed
        self.nodes = {}; self.edges = []
    def node(self, name, **attrs):
        self.nodes[name] = attrs
    def edge(self, src, dst, **attrs):
        self.edges.append((src, dst, attrs))
    def render(self):
        kind = 'digraph' if self.directed else 'graph'
        arrow = '->' if self.directed else '--'
        lines = [f'{kind} {self.name} {{']
        for n, attrs in self.nodes.items():
            a = ', '.join(f'{k}="{v}"' for k,v in attrs.items())
            lines.append(f'  {n}' + (f' [{a}]' if a else '') + ';')
        for s, d, attrs in self.edges:
            a = ', '.join(f'{k}="{v}"' for k,v in attrs.items())
            lines.append(f'  {s} {arrow} {d}' + (f' [{a}]' if a else '') + ';')
        lines.append('}')
        return '\n'.join(lines)

def from_json(data):
    g = Graph(data.get('name','G'), data.get('directed', True))
    for n in data.get('nodes', []):
        if isinstance(n, str): g.node(n)
        else: g.node(n['id'], **{k:v for k,v in n.items() if k!='id'})
    for e in data.get('edges', []):
        g.edge(e['from'], e['to'], **{k:v for k,v in e.items() if k not in ('from','to')})
    return g

if __name__ == '__main__':
    if '--demo' in sys.argv:
        g = Graph('example')
        g.node('A', shape='box', color='red')
        g.node('B', shape='circle')
        g.node('C', shape='diamond')
        g.edge('A', 'B', label='hello')
        g.edge('B', 'C', label='world')
        g.edge('C', 'A', style='dashed')
        print(g.render())
    elif len(sys.argv) > 1:
        data = json.load(open(sys.argv[1]))
        print(from_json(data).render())
    else:
        print("Usage: dot_graph.py <graph.json> | --demo")
