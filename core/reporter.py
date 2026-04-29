
class Reporter:
    def generate(self, issues, patches):
        out=["=== Issues ==="]
        for i in issues:
            out.append(f"{i['type']} | {i['file']} | {i['msg']}")
        out.append("\n=== Patches ===")
        for p in patches:
            out.append(p)
        return "\n".join(out)
