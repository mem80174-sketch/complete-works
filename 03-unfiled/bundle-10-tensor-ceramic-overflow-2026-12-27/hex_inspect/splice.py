p="build_scripts/build_drawings_part8.py"
s=open(p).read()
a=s.index("def draw_fig19(c):")
b=s.index("def main():")
new=open("hex_inspect/new_fig19.py").read()+"\n"+open("hex_inspect/new_fig20.py").read()+"\n"
s=s[:a]+new+s[b:]
open(p,"w").write(s)
print("spliced", s.count("def draw_fig19"), s.count("def draw_fig20"))
