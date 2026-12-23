---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VulkanDeviceFilterLists.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VulkanDeviceFilterLists.html"
source_sha256: ef6164a29a5647bf7e3c4f567339c13f01ddc8efbff2cfd9b45202645f6aa60f
---

# VulkanDeviceFilterLists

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

Set of parameters used to define an Android device or group of Android devices.

Specify a list of parameters to identify an Android device or set of Android devices. Enter values for one or multiple parameters. The parameter values are processed using logical AND operation to check if the device properties match with all the specified values.  
  
Unity ignores the filter if all parameters are empty.

### Properties

| Property | Description |
| --- | --- |
| [vulkanDeviceAllowFilters](VulkanDeviceFilterLists-vulkanDeviceAllowFilters.md) | Specifies a list of VulkanDeviceFilterData parameters to allow Android devices to always use Vulkan API when running Unity applications. This API is only available in the Unity Editor. The list is immutable at runtime. |
| [vulkanDeviceDenyFilters](VulkanDeviceFilterLists-vulkanDeviceDenyFilters.md) | Specifies a list of VulkanDeviceFilterData parameters to restrict Android devices from using Vulkan API when running Unity applications. This API is only available in the Unity Editor. The list is immutable at runtime. |
| [vulkanGraphicsJobsDeviceFilters](VulkanDeviceFilterLists-vulkanGraphicsJobsDeviceFilters.md) | Specifies a list of VulkanGraphicsJobsDeviceFilterData parameters to indicate which Graphics Jobs mode the Android device should use running Unity applications with the Vulkan API. This API is only available in the Unity Editor. The list is immutable at runtime. |

### Constructors

| Constructor | Description |
| --- | --- |
| [VulkanDeviceFilterLists](VulkanDeviceFilterLists-ctor.md) | Create a VulkanDeviceFilterLists. |

### Public Methods

| Method | Description |
| --- | --- |
| [EnsureValidOrThrow](VulkanDeviceFilterLists.EnsureValidOrThrow.md) | Ensures all filters defined in VulkanDeviceFilterData.vulkanDeviceDenyFilters, VulkanDeviceFilterData.vulkanDeviceAllowFilters, and VulkanDeviceFilterData.vulkanGraphicsJobsDeviceFilters are valid. This API is only available in the Unity Editor. |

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
