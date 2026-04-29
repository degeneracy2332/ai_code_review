
class PRParser:
    def parse(self, path):
        changes={}
        current=None
        with open(path) as f:
            for l in f:
                if l.startswith("diff --git"):
                    current=l.split()[2]
                    changes[current]=[]
                elif current:
                    changes[current].append(l)
        return changes
