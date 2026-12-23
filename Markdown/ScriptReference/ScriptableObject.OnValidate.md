---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableObject.OnValidate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableObject.OnValidate.html"
source_sha256: f4059c66dd9932d43c4b06613de5f184f84bb813eb764af95b7782f3da8fe1b1
---

# [ScriptableObject](ScriptableObject.md).OnValidate()

[Switch to Manual](../Manual/class-ScriptableObject.md "Go to ScriptableObject Component in the Manual")

## Declaration

```csharp

```

### Description

Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector.

`OnValidate` is usually used to perform an action after a value changes in the Inspector. For example, making sure that data stays within a certain range.  
  
The following operations aren't supported and can cause errors in your application when performed from `OnValidate`:

- Modifying values on another script.
- Calling [ScriptableSingleton.Save](ScriptableSingleton_1.Save.md).
- Camera rendering operations. A safe alternative is to add a listener to [EditorApplication.update](EditorApplication-update.md) and perform the rendering during the next Editor Update call.
