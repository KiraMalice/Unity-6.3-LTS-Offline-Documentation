---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.html"
source_sha256: 8f4c2f3902dcd16162fc9e8a864e87451f11f3913dbd1d2a32b202385e3c5370
---

# RayTracingShader

class in
UnityEngine.Rendering

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A shader for GPU ray tracing.

This shader should contain at least a `raygeneration` shader.

### Properties

| Property | Description |
| --- | --- |
| [enabledKeywords](Rendering.RayTracingShader-enabledKeywords.md) | An array containing the local shader keywords that are currently enabled for this ray tracing shader. |
| [keywordSpace](Rendering.RayTracingShader-keywordSpace.md) | The local keyword space of this ray tracing shader. |
| [maxRecursionDepth](Rendering.RayTracingShader-maxRecursionDepth.md) | The maximum number of ray bounces this shader can trace (Read Only). |
| [shaderKeywords](Rendering.RayTracingShader-shaderKeywords.md) | An array containing names of the local shader keywords that are currently enabled for this ray tracing shader. |

### Public Methods

| Method | Description |
| --- | --- |
| [DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md) | Disables a local shader keyword for this ray tracing shader. |
| [Dispatch](Rendering.RayTracingShader.Dispatch.md) | Dispatches this RayTracingShader. |
| [DispatchIndirect](Rendering.RayTracingShader.DispatchIndirect.md) | Dispatches this RayTracingShader. |
| [EnableKeyword](Rendering.RayTracingShader.EnableKeyword.md) | Enables a local shader keyword for this ray tracing shader. |
| [IsKeywordEnabled](Rendering.RayTracingShader.IsKeywordEnabled.md) | Checks whether a local shader keyword is enabled for this ray tracing shader. |
| [SetAccelerationStructure](Rendering.RayTracingShader.SetAccelerationStructure.md) | Sets the value for RayTracingAccelerationStructure property of this RayTracingShader. |
| [SetBool](Rendering.RayTracingShader.SetBool.md) | Sets the value of a boolean uniform. |
| [SetBuffer](Rendering.RayTracingShader.SetBuffer.md) | Binds an input or output compute buffer. |
| [SetConstantBuffer](Rendering.RayTracingShader.SetConstantBuffer.md) | Binds a constant buffer created through a ComputeBuffer or a GraphicsBuffer. |
| [SetFloat](Rendering.RayTracingShader.SetFloat.md) | Sets the value of a float uniform. |
| [SetFloats](Rendering.RayTracingShader.SetFloats.md) | Sets the values for a float array uniform. |
| [SetInt](Rendering.RayTracingShader.SetInt.md) | Sets the value of a int uniform. |
| [SetInts](Rendering.RayTracingShader.SetInts.md) | Sets the values for a int array uniform. |
| [SetKeyword](Rendering.RayTracingShader.SetKeyword.md) | Sets the state of a local shader keyword for this ray tracing shader. |
| [SetMatrix](Rendering.RayTracingShader.SetMatrix.md) | Sets the value of a matrix uniform. |
| [SetMatrixArray](Rendering.RayTracingShader.SetMatrixArray.md) | Sets a matrix array uniform. |
| [SetShaderPass](Rendering.RayTracingShader.SetShaderPass.md) | Selects which Shader Pass to use when executing ray/geometry intersection shaders. |
| [SetTexture](Rendering.RayTracingShader.SetTexture.md) | Binds a texture resource. This can be a input or an output texture (UAV). |
| [SetTextureFromGlobal](Rendering.RayTracingShader.SetTextureFromGlobal.md) | Binds a global texture to a RayTracingShader. |
| [SetVector](Rendering.RayTracingShader.SetVector.md) | Sets the value for a vector uniform. |
| [SetVectorArray](Rendering.RayTracingShader.SetVectorArray.md) | Sets a vector array uniform. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
