---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.IconSizeScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.IconSizeScope.html"
source_sha256: 3129b57ee6ed9c1cda9ed50a2c7e459d143384c32350d5a794562afbc9a3ae63
---

# IconSizeScope

class in
UnityEditor

## Declaration

```csharp

```

### Description

Disposable scope helper for [GetIconSize](EditorGUIUtility.GetIconSize.md) / [SetIconSize](EditorGUIUtility.SetIconSize.md).

Set icons rendered as part of [[GUIContent], and within this scope, to render at a specific size.  
  
Additional resources: [GetIconSize](EditorGUIUtility.GetIconSize.md).
Additional resources: [SetIconSize](EditorGUIUtility.SetIconSize.md).

```csharp
using UnityEngine;
using UnityEditor;

public class ExampleClass : MonoBehaviour
{
    void ExampleMethod()
    {
        var myIconSize = new Vector2(16, 16);
        using (new EditorGUIUtility.IconSizeScope(myIconSize))
        {
            // Block of code that renders icons as part of GUIContent
            // Icons rendered here use myIconSize
        }
        // Here, the code now reverts to original icon size
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUIUtility.IconSizeScope](EditorGUIUtility.IconSizeScope-ctor.md) | Begin an IconSizeScope. |
