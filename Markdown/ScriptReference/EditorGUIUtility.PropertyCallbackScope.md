---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.PropertyCallbackScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.PropertyCallbackScope.html"
source_sha256: eeefd81d56236d791ae3e0b0071f800b5bc580b9bde3cc46ac3637e6238bc3ba
---

# PropertyCallbackScope

class in
UnityEditor

## Declaration

```csharp

```

### Description

Specifies a scope in which a callback gets called before each property is rendered.

Defines a scope in which a callback function is set to be called before each property is rendered.  
  
 Additional resources: [BeginPropertyScope](EditorGUIUtility.BeginPropertyScope.md).

```csharp
using UnityEngine;
using UnityEditor;

class MyEditor : EditorWindow
{
    void OnGUI()
    {
        using (var s = new EditorGUIUtility.PropertyCallbackScope((rect, property) => { Debug.Log($"About to draw property path {property.propertyPath}"); }))
        {
            // Block of code with controls
        }
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUIUtility.PropertyCallbackScope](EditorGUIUtility.PropertyCallbackScope-ctor.md) | Begin an PropertyCallbackScope. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](EditorGUIUtility.PropertyCallbackScope.Dispose.md) | Releases the callback. |
