---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/AsynchronousShaderCompilation-detect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/AsynchronousShaderCompilation-detect.html"
source_sha256: 82da3efd7c0a144b46c90ca34c980cc461311e9b2168bdb644a2770f73c1b75e
---

# Detect asynchronous shader compilation

You can use C# APIs to monitor the state of asynchronous shader compilation, and perform operations when this state changes.

This is most likely useful in [advanced rendering](AsynchronousShaderCompilation-avoid-cyan-placeholder-shaders.md); if the placeholder shader pollutes your generated data, you can wait until compilation is complete, discard the polluted data, and regenerate a new set with the correct shader variants.

If you already know which material you are interested in, you can use `ShaderUtil.IsPassCompiled` to check the compilation status of the shader variant. When the status changes *Uncompiled* to *Compiled*, compilation is complete.

If you do not know which material you are interested in, or if you are interested in more than one material, you can use `ShaderUtil.anythingCompiling` to detect whether Unity is compiling any shader variants asynchronously. When this changes from `true` to `false`, all current compilation is complete.
