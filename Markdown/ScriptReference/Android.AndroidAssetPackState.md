---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPackState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPackState.html"
source_sha256: 49570b2369ea46b4813ac1173d57fc442b3bdf3b3521b46e463649e1b640cd42
---

# AndroidAssetPackState

class in
UnityEngine.Android

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

Represents the state of a single Android asset pack.

The state is received as a callback after AndroidAssetPacks.GetAssetPackStateAsync is called.
Additional resources: [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md).

### Properties

| Property | Description |
| --- | --- |
| [error](Android.AndroidAssetPackState-error.md) | Indicates an error code that describes what happened when querying the Android asset pack state. |
| [name](Android.AndroidAssetPackState-name.md) | The name of the Android asset pack the status query is for. |
| [status](Android.AndroidAssetPackState-status.md) | The status of the Android asset pack. |
