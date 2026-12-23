---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/D3D12DeviceFilterLists.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/D3D12DeviceFilterLists.html"
source_sha256: 21ba732020881d458ec4379c692bfb21ed04d5c9337144046b7def759d8e0d73
---

# D3D12DeviceFilterLists

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Set of parameters used to define a Windows device or group of Windows devices.

Specify a list of parameters to identify a Windows device or set of Windows devices. Enter values for one or multiple parameters. The parameter values are processed using logical AND operation to check if the device properties match with all the specified values.  
  
 Unity ignores the filter if all parameters are empty.

### Properties

| Property | Description |
| --- | --- |
| [d3D12DeviceAllowFilters](D3D12DeviceFilterLists-d3D12DeviceAllowFilters.md) | Specifies a list of D3D12DeviceFilterData parameters to allow Windows devices to always use D3D12 API when running Unity applications. This API is only available in the Unity Editor. The list is immutable at runtime. |
| [d3D12DeviceDenyFilters](D3D12DeviceFilterLists-d3D12DeviceDenyFilters.md) | Specifies a list of D3D12DeviceFilterData parameters to restrict Windows devices from using D3D12 API when running Unity applications. This API is only available in the Unity Editor. The list is immutable at runtime. |
| [d3D12GraphicsJobsDeviceFilters](D3D12DeviceFilterLists-d3D12GraphicsJobsDeviceFilters.md) | Specifies a list of D3D12GraphicsJobsDeviceFilterData parameters to indicate which Graphics Jobs mode the Windows device should use running Unity applications with the D3D12 API. This API is only available in the Unity Editor. The list is immutable at runtime. |

### Constructors

| Constructor | Description |
| --- | --- |
| [D3D12DeviceFilterLists](D3D12DeviceFilterLists-ctor.md) | Create a D3D12DeviceFilterLists. |

### Public Methods

| Method | Description |
| --- | --- |
| [EnsureValidOrThrow](D3D12DeviceFilterLists.EnsureValidOrThrow.md) | Ensures all filters defined in D3D12DeviceFilterData.d3D12DeviceDenyFilters, D3D12DeviceFilterData.d3D12DeviceAllowFilters, and D3D12DeviceFilterData.d3D12GraphicsJobsDeviceFilters are valid. This API is only available in the Unity Editor. |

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
