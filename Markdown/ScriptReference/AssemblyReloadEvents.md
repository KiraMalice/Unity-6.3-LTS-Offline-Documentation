---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssemblyReloadEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssemblyReloadEvents.html"
source_sha256: 769e88269df7126ec8c418e0909429f50034b2a139944bc4ac5b8ecb5ec02d2c
---

# AssemblyReloadEvents

class in
UnityEditor

## Declaration

```csharp

```

### Description

This class has event dispatchers for assembly reload events.

```csharp
using UnityEditor;
using UnityEngine;

public class MyWindow : EditorWindow
{
    [MenuItem("Test/Show My Window")]
    static void Init()
    {
        GetWindow<MyWindow>();
    }

    void OnEnable()
    {
        AssemblyReloadEvents.beforeAssemblyReload += OnBeforeAssemblyReload;
        AssemblyReloadEvents.afterAssemblyReload += OnAfterAssemblyReload;
    }

    void OnDisable()
    {
        AssemblyReloadEvents.beforeAssemblyReload -= OnBeforeAssemblyReload;
        AssemblyReloadEvents.afterAssemblyReload -= OnAfterAssemblyReload;
    }

    public void OnBeforeAssemblyReload()
    {
        Debug.Log("Before Assembly Reload");
    }

    public void OnAfterAssemblyReload()
    {
        Debug.Log("After Assembly Reload");
    }
}
```

### Events

| Event | Description |
| --- | --- |
| [afterAssemblyReload](AssemblyReloadEvents-afterAssemblyReload.md) | This event is dispatched just after Unity have reloaded all assemblies. |
| [beforeAssemblyReload](AssemblyReloadEvents-beforeAssemblyReload.md) | This event is dispatched just before Unity reloads all assemblies. |

### Delegates

| Delegate | Description |
| --- | --- |
| [AssemblyReloadCallback](AssemblyReloadEvents.AssemblyReloadCallback.md) | Delegate used for assembly reload events. |
