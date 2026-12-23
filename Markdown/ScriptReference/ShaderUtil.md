---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.html"
source_sha256: 221eea5a02a50d501b5749bbeaf9bc3b32249da325e8c061276c4731cc5695d3
---

# ShaderUtil

class in
UnityEditor

## Declaration

```csharp

```

### Description

Utility methods to assist with working with shaders from the Editor.

This class contains methods you can use to do the following:

- Manage shader compilation. Refer to [CompilePass](ShaderUtil.CompilePass.md).
- Create shader assets. Refer to [CreateShaderAsset](ShaderUtil.CreateShaderAsset.md).
- Access common shader information. Refer to [GetShaderData](ShaderUtil.GetShaderData.md).

Additional resources: [Shader](Shader.md), [ComputeShader](ComputeShader.md), [RayTracingShader](Rendering.RayTracingShader.md), [ShaderData](ShaderData.md).

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;

// Adds a new Editor menu item called Example. Select a shader
// asset in the Project window, then select
// Example > PrintLightModeTagExample from the Editor menu. The value of all
// "LightMode" tags present in any pass of the shader will be printed to
// the console.
public class PrintLightModeTagExample
{
    [MenuItem("Example/PrintLightModeTagExample")]
    static void MenuCallback()
    {
        // If the selected object is a shader...
        if (Selection.activeObject is Shader selectedShader)
        {
            // For each subshader...
            ShaderData selectedShaderData = ShaderUtil.GetShaderData(selectedShader);
            for (int subShaderIndex = 0; subShaderIndex < selectedShaderData.SubshaderCount; ++subShaderIndex)
            {
                // For each pass...
                ShaderData.Subshader subShaderData = selectedShaderData.GetSubshader(subShaderIndex);
                for (int passIndex = 0; passIndex < subShaderData.PassCount; ++passIndex)
                {
                    ShaderData.Pass passData = subShaderData.GetPass(passIndex);

                    // If the pass has a "LightMode" tag, print its value
                    ShaderTagId lightModeValue = passData.FindTagValue(new ShaderTagId("LightMode"));
                    if (lightModeValue != ShaderTagId.none)
                    {
                        Debug.Log($"Pass '{passData.Name}' in SubShader {subShaderIndex} of "
                            + $"Shader '{selectedShader.name}' has LightMode '{lightModeValue.name}'.");
                    }
                }
            }
        }
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [allowAsyncCompilation](ShaderUtil-allowAsyncCompilation.md) | When true, asynchronous Shader compilation is allowed at the current call site. |
| [anythingCompiling](ShaderUtil-anythingCompiling.md) | When true, the Editor is compiling some Shaders asynchronously at the point of query. |
| [disableShaderOptimization](ShaderUtil-disableShaderOptimization.md) | Disables shader optimization in the Editor. |
| [hardwareSupportsRectRenderTexture](ShaderUtil-hardwareSupportsRectRenderTexture.md) | Does the current hardware support render textues. |

### Static Methods

| Method | Description |
| --- | --- |
| [ClearCachedData](ShaderUtil.ClearCachedData.md) | Clears all internally-cached data that was generated for the given shader, such as errors and compilation info. |
| [ClearShaderMessages](ShaderUtil.ClearShaderMessages.md) | Clear compile time messages for the given shader. |
| [CompilePass](ShaderUtil.CompilePass.md) | Request the Editor to compile the Shader Variant needed for the specific pass of the given Material. |
| [CreateComputeShaderAsset](ShaderUtil.CreateComputeShaderAsset.md) | Creates a new ComputeShader object from the provided source code string. You can use this method alongside the ScriptedImporter to create custom compute shader generation tools in the Editor. |
| [CreateRayTracingShaderAsset](ShaderUtil.CreateRayTracingShaderAsset.md) | Creates a new RayTracingShader object from the provided source code string. You can use this method alongside the ScriptedImporter to create custom ray tracing shader generation tools in the Editor. |
| [CreateShaderAsset](ShaderUtil.CreateShaderAsset.md) | Creates a new Shader object from the provided source code string. You can use this method alongside the ScriptedImporter to create custom shader generation tools in the Editor. |
| [GetAllShaderInfo](ShaderUtil.GetAllShaderInfo.md) | Returns an array of ShaderInfo of all available shaders. That includes built-in shaders. |
| [GetAnyHitShaderName](ShaderUtil.GetAnyHitShaderName.md) | Returns the name of a user-defined any hit shader from within a RayTracingShader. |
| [GetAnyHitShaderRayPayloadSize](ShaderUtil.GetAnyHitShaderRayPayloadSize.md) | Returns the ray payload size of a user-defined any hit shader from within a RayTracingShader. |
| [GetCallableShaderCount](ShaderUtil.GetCallableShaderCount.md) | Returns the number of callable shaders defined whitin a given RayTracingShader. |
| [GetCallableShaderName](ShaderUtil.GetCallableShaderName.md) | Returns the name of a user-defined callable Shader from within a RayTracingShader. |
| [GetCallableShaderParamSize](ShaderUtil.GetCallableShaderParamSize.md) | Returns the parameter size of a user-defined callable shader from within a RayTracingShader. |
| [GetClosestHitShaderName](ShaderUtil.GetClosestHitShaderName.md) | Returns the name of a user-defined closest hit shader from within a RayTracingShader. |
| [GetClosestHitShaderRayPayloadSize](ShaderUtil.GetClosestHitShaderRayPayloadSize.md) | Returns the ray payload size of a user-defined closest hit shader from within a RayTracingShader. |
| [GetComputeShaderMessageCount](ShaderUtil.GetComputeShaderMessageCount.md) | Returns the number of errors and warnings generated by the Unity Shader Compiler for the given ComputeShader. |
| [GetComputeShaderMessages](ShaderUtil.GetComputeShaderMessages.md) | Returns each error and warning generated by the Unity Shader Compiler for the given ComputeShader. |
| [GetCurrentCustomEditor](ShaderUtil.GetCurrentCustomEditor.md) | Gets the current custom editor for the shader you pass in.Depending on the render pipeline asset assigned in your Graphics Settings, the custom editor can change if the shader has a different custom editor for one or multiple render pipeline assets. |
| [GetCustomEditorForRenderPipeline](ShaderUtil.GetCustomEditorForRenderPipeline.md) | Gets the shader's custom editor class name for a specific render pipeline asset type. |
| [GetIntersectionShaderName](ShaderUtil.GetIntersectionShaderName.md) | Returns the name of a user-defined intersection shader from within a RayTracingShader. |
| [GetMissShaderCount](ShaderUtil.GetMissShaderCount.md) | Returns the number of miss Shaders defined whitin a given RayTracingShader. |
| [GetMissShaderName](ShaderUtil.GetMissShaderName.md) | Returns the name of a user-defined miss Shader from within a RayTracingShader. |
| [GetMissShaderRayPayloadSize](ShaderUtil.GetMissShaderRayPayloadSize.md) | Returns the ray payload size of a user-defined miss Shader from within a RayTracingShader. |
| [GetPassKeywords](ShaderUtil.GetPassKeywords.md) | Gets the local shader keywords that are valid for a Pass within a particular shader. |
| [GetRayGenerationShaderCount](ShaderUtil.GetRayGenerationShaderCount.md) | Returns the number of ray generation Shaders defined whitin a given RayTracingShader. |
| [GetRayGenerationShaderName](ShaderUtil.GetRayGenerationShaderName.md) | Returns the name of a user-defined ray generation Shader from within a RayTracingShader. |
| [GetRayTracingShaderMessageCount](ShaderUtil.GetRayTracingShaderMessageCount.md) | Returns the number of errors and warnings generated by the Shader Compiler for the given RayTracingShader. |
| [GetRayTracingShaderMessages](ShaderUtil.GetRayTracingShaderMessages.md) | Returns each error and warning generated by the Shader Compiler for the given RayTracingShader. |
| [GetShaderData](ShaderUtil.GetShaderData.md) | Get the shader data for a specific shader. |
| [GetShaderInfo](ShaderUtil.GetShaderInfo.md) | Gets ShaderInfo for the given shader. |
| [GetShaderMessageCount](ShaderUtil.GetShaderMessageCount.md) | Returns the number of errors and warnings generated by the Unity Shader Compiler for the given Shader. |
| [GetShaderMessages](ShaderUtil.GetShaderMessages.md) | Returns each error and warning generated by the Unity Shader Compiler for the given Shader. |
| [GetShaderPlatformKeywordsForBuildTarget](ShaderUtil.GetShaderPlatformKeywordsForBuildTarget.md) | Gets the platform keywords for a shader, given a shader compiler platform, build target, and optional graphics tier. These platform keywords are necessary to properly compile a shader for a given target. |
| [HasProceduralInstancing](ShaderUtil.HasProceduralInstancing.md) | Determines whether the specified Shader contains a valid Procedural Instancing variant. |
| [IsGraphicsAPISupported](ShaderUtil.IsGraphicsAPISupported.md) | Checks whether the given shader pass supports the provided graphics API. |
| [IsPassCompiled](ShaderUtil.IsPassCompiled.md) | Checks if the Shader variant for the given pass in the Material has already been compiled. |
| [PassHasKeyword](ShaderUtil.PassHasKeyword.md) | Checks whether a local shader keyword is valid for a Pass within a particular shader. |
| [RegisterShader](ShaderUtil.RegisterShader.md) | Register a user created shader. |
| [RestoreAsyncCompilation](ShaderUtil.RestoreAsyncCompilation.md) | Restores the previous Shader compilation mode in this CommandBuffer scope. |
| [SetAsyncCompilation](ShaderUtil.SetAsyncCompilation.md) | Adds shader compilation mode command in the CommandBuffer. |
| [ShaderHasError](ShaderUtil.ShaderHasError.md) | Checks if a shader has any compilation errors. Ignores warnings. |
| [ShaderHasWarnings](ShaderUtil.ShaderHasWarnings.md) | Checks if a shader has any compilation warnings. Ignores errors. |
| [UpdateShaderAsset](ShaderUtil.UpdateShaderAsset.md) | Replaces the existing source code in the specified shader with the source code in the supplied string. |
