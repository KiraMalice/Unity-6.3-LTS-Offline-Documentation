---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ShaderWarmup.WarmupShaderFromCollection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ShaderWarmup.WarmupShaderFromCollection.html"
source_sha256: 0c1013f17939719acd78b9d4f7a087a3d50123f87150459f6e071b101b6e8f66
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ShaderWarmup](Experimental.Rendering.ShaderWarmup.md).WarmupShaderFromCollection

## Declaration

```csharp
public static void WarmupShaderFromCollection(ShaderVariantCollection collection,
Shader shader,
Experimental.Rendering.ShaderWarmupSetup setup);
```

### Description

Prewarms the shader variants for a given [Shader](Shader.md) that are in a given [ShaderVariantCollection](ShaderVariantCollection.md), using a given rendering configuration.

For information on shader loading and prewarming, including a list of different prewarming techniques, see [Shader loading](../Manual/shader-loading.md).  
  
Unity needs more information to correctly build GPU representations of the shader variants ('pipeline state objects' or PSOs) if your application runs on one of the following graphics APIs:

- DirectX 12
- Metal
- Vulkan

If Unity has this information, it's more likely the prewarmed variants match what the GPU needs when it renders your Scene.  
  
To provide Unity with more information, you can do the following:

- Use the `setup` parameter to specify the vertex data layout you use with the shader.
- Before you call `WarmupShader`, set the render state so it's as close as possible to the state you use with the shader. For example, set the [format of the render target](RenderTextureFormat.md), or use [render state commands](../Manual/shader-shaderlab-commands.md) to set states such as blend mode.

Unity also asynchronously prewarms shader variants using multiple background threads, if your application runs on a platform that supports it. Unity uses as many threads as it can. In your built application, you can use the `-max-async-pso-job-count` [command line argument](../Manual/PlayerCommandLineArguments.md) to set the number of threads Unity uses.  
  
Additional resources: [ShaderWarmup.WarmupShader](Experimental.Rendering.ShaderWarmup.WarmupShader.md), [Shader.WarmupAllShaders](Shader.WarmupAllShaders.md), [ShaderVariantCollection.WarmUp](ShaderVariantCollection.WarmUp.md), [Shader loading](../Manual/shader-loading.md)
