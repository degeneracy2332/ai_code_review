
class PatchGenerator:
    def generate(self, issues):
        patches=[]
        for i in issues:
            if "fix" in i:
                patches.append(i["fix"])
        return patches
