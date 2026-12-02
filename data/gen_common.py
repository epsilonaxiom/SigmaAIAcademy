from py_ai_common import helpers, verify
COURSE = "Generative AI: Images, Audio and Video"
UNITS = ["What Is Generative AI?", "Autoencoders: Compress and Rebuild", "Variational Autoencoders: Sampling New Images",
         "Diffusion Models: From Noise to Images", "Guided Generation: Labels and Prompts", "Generating Audio",
         "Generating Video", "A Complete Generative AI Project"]


def run(lines):
    """execute code lines (silently) and return the namespace, so slides can show real generated images"""
    import io, contextlib
    g = {"__name__": "__main__"}
    with contextlib.redirect_stdout(io.StringIO()):
        exec("\n".join(lines), g)
    return g


def px(v):
    """one 64-value digit as an 8x8 list of plain floats"""
    return [[float(v[r * 8 + c]) for c in range(8)] for r in range(8)]
