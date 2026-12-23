---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.SerializedPropertyCallbackFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.SerializedPropertyCallbackFunction.html"
source_sha256: 0b70ea291ebba3d4ad1566fc0b04a9b2b866e64ff4e02d053f83ce9a4ef784ff
---

# [EditorApplication](EditorApplication.md).SerializedPropertyCallbackFunction

## Declaration

```csharp
public delegate void SerializedPropertyCallbackFunction(GenericMenu menu,
SerializedProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menu | The contextual menu which is about to be shown to the user. |
| property | The property for which the contextual menu is shown. |

### Description

Delegate to be called from [EditorApplication](EditorApplication.md) contextual inspector callbacks.

SerializedPropertyCallbackFunction is used by [EditorApplication.contextualPropertyMenu](EditorApplication-contextualPropertyMenu.md).
