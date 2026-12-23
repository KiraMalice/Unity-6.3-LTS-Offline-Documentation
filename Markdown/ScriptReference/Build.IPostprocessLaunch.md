---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IPostprocessLaunch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IPostprocessLaunch.html"
source_sha256: 2408ba8345eb77e8fc9d5674c373e63c71c6fba88ef6b87891d5a04507111c5c
---

# IPostprocessLaunch

interface in
UnityEditor.Build

  

Implements interfaces:[IOrderedCallback](Build.IOrderedCallback.md)

## Declaration

```csharp

```

### Description

Interface for receiving a callback after the application is launched on a target device.

Unity invokes `OnPostprocessLaunch` callback after attempting to launch the application. For more information about build callbacks, refer to [Use build callbacks](../Manual/build-callbacks.md).

### Public Methods

| Method | Description |
| --- | --- |
| [OnPostprocessLaunch](Build.IPostprocessLaunch.OnPostprocessLaunch.md) | Implement this method to receive a callback after Unity attempts to launch the application. |
