---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.XRModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.XRModule.html"
source_sha256: b7f6acbe133354d5fc7492f00088d5d627e845edf80455f803493330571984d8
---

# UnityEngine.XRModule

## Declaration

```csharp

```

### Description

The XR module contains the VR and AR related platform support functionality.

### Classes

| Class | Description |
| --- | --- |
| [CommonUsages](XR.CommonUsages.md) | Defines static variables that are used to retrieve input features from XR.InputDevice.TryGetFeatureValue. |
| [InputDevices](XR.InputDevices.md) | An interface for accessing devices in the XR input subsytem. |
| [InputTracking](XR.InputTracking.md) | A collection of methods and properties for accessing XR input devices by their XR Node representation. |
| [XRDisplaySubsystem](XR.XRDisplaySubsystem.md) | An XRDisplaySubsystem controls rendering to a head tracked display. |
| [XRDisplaySubsystemDescriptor](XR.XRDisplaySubsystemDescriptor.md) | Class providing information about XRDisplaySubsystem registration. |
| [XRInputSubsystem](XR.XRInputSubsystem.md) | XRInputSubsystem Instance is used to enable and disable the inputs coming from a specific plugin. |
| [XRInputSubsystemDescriptor](XR.XRInputSubsystemDescriptor.md) | Information about an Input subsystem. |
| [XRMeshSubsystem](XR.XRMeshSubsystem.md) | Allows external systems to provide dynamic meshes to Unity. |
| [XRMeshSubsystemDescriptor](XR.XRMeshSubsystemDescriptor.md) | Information about an XRMeshSubsystem. |
| [XRStats](XR.Provider.XRStats.md) | Provides timing and other statistics from XR subsystems. |

### Structs

| Struct | Description |
| --- | --- |
| [Bone](XR.Bone.md) | A tracked bone on the device at an XRNode in the XR input subsystem. |
| [Eyes](XR.Eyes.md) | Contains eye tracking data from the device at an XRNode in the XR input subsystem. |
| [Hand](XR.Hand.md) | A tracked hand on the device at an XRNode in the XR input subsystem. |
| [HapticCapabilities](XR.HapticCapabilities.md) | Describes the haptic capabilities of the device at an XRNode in the XR input subsystem. |
| [InputDevice](XR.InputDevice.md) | Defines an input device in the XR input subsystem. |
| [InputFeatureUsage](XR.InputFeatureUsage.md) | Defines a generic usage that maps to an input feature on a device. Use the As method to turn into a generic usage. |
| [InputFeatureUsage<T0>](XR.InputFeatureUsage_1.md) | Defines a generic usage that maps to an input feature on a device. |
| [MeshGenerationResult](XR.MeshGenerationResult.md) | Contains event information related to a generated mesh. |
| [MeshId](XR.MeshId.md) | A session-unique identifier for trackables in the environment, e.g., planes and feature points. |
| [MeshInfo](XR.MeshInfo.md) | Contains state information related to a tracked mesh. |
| [MeshTransform](XR.MeshTransform.md) | Contains transform information related to a tracked mesh. |
| [XRMirrorViewBlitMode](XR.XRMirrorViewBlitMode.md) | Engine reserved blit modes. Blit mode capabilities should be queried from XRDisplaySubsystemDescriptor.GetAvailableMirrorBlitModeCount and XRDisplaySubsystemDescriptor.GetMirrorBlitModeByIndex. |
| [XRMirrorViewBlitModeDesc](XR.XRMirrorViewBlitModeDesc.md) | Struct that describes the mirror view blit mode. |
| [XRNodeState](XR.XRNodeState.md) | Describes the state of a node tracked by an XR system. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [HandFinger](XR.HandFinger.md) | Enumeration describing the AR rendering mode used with Hand. |
| [InputDeviceCharacteristics](XR.InputDeviceCharacteristics.md) | A set of bit flags describing InputDevice characteristics. |
| [InputDeviceRole](XR.InputDeviceRole.md) | Enumeration describing the role of a InputDevice in providing input. |
| [InputTrackingState](XR.InputTrackingState.md) | Represents the values being tracked for this device. |
| [MeshChangeState](XR.MeshChangeState.md) | The state of a tracked mesh since the last query. |
| [MeshGenerationOptions](XR.MeshGenerationOptions.md) | Options for generating meshes. |
| [MeshGenerationStatus](XR.MeshGenerationStatus.md) | The status of a XRMeshSubsystem.GenerateMeshAsync. |
| [MeshVertexAttributes](XR.MeshVertexAttributes.md) | A set of vertex attributes. |
| [TrackingOriginModeFlags](XR.TrackingOriginModeFlags.md) | This enum provides context to where the 0,0,0 point of tracking for InputDevices is. |
| [XRNode](XR.XRNode.md) | Enumeration of XR nodes which can be updated by XR input or sent haptic data. |
