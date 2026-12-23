---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.SetTemporaryProjectKeepPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.SetTemporaryProjectKeepPath.html"
source_sha256: f1a3fa3dabb9bf680b7f937856869156cb049a29a74bedf4a3951858fff652d5
---

# [EditorApplication](EditorApplication.md).SetTemporaryProjectKeepPath

## Declaration

```csharp
public static void SetTemporaryProjectKeepPath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path that the current temporary project should be relocated to when closing it. |

### Description

Sets the path that Unity should store the current temporary project at, when the project is closed.

Usually, when the user closes a temporary project (by opening another project, or exiting Unity), they are prompted to keep the project by selecting a permanent location for it. If you pass a non-empty path to this function, the prompt will be bypassed and the temporary project will be automatically relocated to the provided path.  
  
It is an error to call this API if [EditorApplication.isTemporaryProject](EditorApplication-isTemporaryProject.md) is not true.
