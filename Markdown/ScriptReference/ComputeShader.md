---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.html"
source_sha256: 03f58c125deb3852b2d1b982f06e83c165d80c9acbeff011702de235aeaff153
---

# ComputeShader

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp

```

### Description

Compute Shader asset.

Compute shaders are programs that run on the GPU outside of the normal rendering pipeline.
They correspond to compute shader assets in the project (.compute files).  
  
Compute shader support can be queried runtime using [SystemInfo.supportsComputeShaders](SystemInfo-supportsComputeShaders.md). See [Compute Shaders](../Manual/class-ComputeShader.md) overview for more info about platforms supporting compute shaders.  
  
Additional resources: [ComputeBuffer](ComputeBuffer.md) class, [Compute Shaders](../Manual/class-ComputeShader.md) overview.

### Properties

| Property | Description |
| --- | --- |
| [enabledKeywords](ComputeShader-enabledKeywords.md) | An array containing the local shader keywords that are currently enabled for this compute shader. |
| [keywordSpace](ComputeShader-keywordSpace.md) | The local keyword space of this compute shader. |
| [shaderKeywords](ComputeShader-shaderKeywords.md) | An array containing names of the local shader keywords that are currently enabled for this compute shader. |

### Public Methods

| Method | Description |
| --- | --- |
| [DisableKeyword](ComputeShader.DisableKeyword.md) | Disables a local shader keyword for this compute shader. |
| [Dispatch](ComputeShader.Dispatch.md) | Execute a compute shader. |
| [DispatchIndirect](ComputeShader.DispatchIndirect.md) | Execute a compute shader. |
| [EnableKeyword](ComputeShader.EnableKeyword.md) | Enables a local shader keyword for this compute shader. |
| [FindKernel](ComputeShader.FindKernel.md) | Find ComputeShader kernel index. |
| [GetKernelThreadGroupSizes](ComputeShader.GetKernelThreadGroupSizes.md) | Get kernel thread group sizes. |
| [HasKernel](ComputeShader.HasKernel.md) | Checks whether a shader contains a given kernel. |
| [IsKeywordEnabled](ComputeShader.IsKeywordEnabled.md) | Checks whether a local shader keyword is enabled for this compute shader. |
| [IsSupported](ComputeShader.IsSupported.md) | Allows you to check whether the current end user device supports the features required to run the specified compute shader kernel. |
| [SetBool](ComputeShader.SetBool.md) | Set a bool parameter. |
| [SetBuffer](ComputeShader.SetBuffer.md) | Sets an input or output compute buffer. |
| [SetConstantBuffer](ComputeShader.SetConstantBuffer.md) | Sets a ComputeBuffer or GraphicsBuffer as a named constant buffer for the ComputeShader. |
| [SetFloat](ComputeShader.SetFloat.md) | Set a float parameter. |
| [SetFloats](ComputeShader.SetFloats.md) | Set multiple consecutive float parameters at once. |
| [SetInt](ComputeShader.SetInt.md) | Set an integer parameter. |
| [SetInts](ComputeShader.SetInts.md) | Set multiple consecutive integer parameters at once. |
| [SetKeyword](ComputeShader.SetKeyword.md) | Sets the state of a local shader keyword for this compute shader. |
| [SetMatrix](ComputeShader.SetMatrix.md) | Set a Matrix parameter. |
| [SetMatrixArray](ComputeShader.SetMatrixArray.md) | Set a Matrix array parameter. |
| [SetRayTracingAccelerationStructure](ComputeShader.SetRayTracingAccelerationStructure.md) | Sets a RayTracingAccelerationStructure to be used for Inline Ray Tracing (Ray Queries). |
| [SetTexture](ComputeShader.SetTexture.md) | Set a texture parameter. |
| [SetTextureFromGlobal](ComputeShader.SetTextureFromGlobal.md) | Set a texture parameter from a global texture property. |
| [SetVector](ComputeShader.SetVector.md) | Set a vector parameter. |
| [SetVectorArray](ComputeShader.SetVectorArray.md) | Set a vector array parameter. |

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
