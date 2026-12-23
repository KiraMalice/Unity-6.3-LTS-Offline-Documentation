---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DrivenRectTransformTracker.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DrivenRectTransformTracker.html"
source_sha256: c4f0f59e4c9f28e317508e4a0a627ff3a77f324631d06690cd07004f956672fd
---

# DrivenRectTransformTracker

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A component can be designed to drive a RectTransform. The DrivenRectTransformTracker struct is used to specify which RectTransforms it is driving.

Driving a RectTransform means that the values of the driven RectTransform are controlled by that component. These driven values cannot be edited in the Inspector (they are shown as disabled). They also won't be saved when saving a Scene, which prevents undesired Scene file changes.  
  
Whenever the component is changing values of driven RectTransforms, it should first call the Clear method and then use the Add method to add all RectTransforms it is driving. The Clear method should also be called in the OnDisable callback of the component.

### Public Methods

| Method | Description |
| --- | --- |
| [Add](DrivenRectTransformTracker.Add.md) | Add a RectTransform to be driven. |
| [Clear](DrivenRectTransformTracker.Clear.md) | Clear the list of RectTransforms being driven. |

### Static Methods

| Method | Description |
| --- | --- |
| [StartRecordingUndo](DrivenRectTransformTracker.StartRecordingUndo.md) | Resume recording undo of driven RectTransforms. |
| [StopRecordingUndo](DrivenRectTransformTracker.StopRecordingUndo.md) | Stop recording undo actions from driven RectTransforms. |
