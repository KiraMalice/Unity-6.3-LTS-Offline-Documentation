---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-ComputeShader-run.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-ComputeShader-run.html"
source_sha256: 9f02300751d613bbdc92cddab5c64d22e5e4acbae675a2af7bd0d16f44d47847
---

# Run a compute shader

In your script, define a variable of ComputeShader type and assign a reference to the Asset. This allows you to invoke them with [ComputeShader.Dispatch](../ScriptReference/ComputeShader.Dispatch.md) function. See Unity documentation on [ComputeShader class](../ScriptReference/ComputeShader.md) for more details.

Closely related to compute shaders is a [ComputeBuffer](../ScriptReference/ComputeBuffer.md) class, which defines arbitrary data buffer (“structured buffer” in DX11 lingo). [Render Textures](../ScriptReference/RenderTexture.md) can also be written into from compute shaders, if they have “random access” flag set (“unordered access view” in DX11). See [RenderTexture.enableRandomWrite](../ScriptReference/RenderTexture-enableRandomWrite.md) to learn more about this.
