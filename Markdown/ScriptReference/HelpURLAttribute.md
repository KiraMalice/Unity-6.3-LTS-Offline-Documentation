---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HelpURLAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HelpURLAttribute.html"
source_sha256: 69cb5daca0b6f78ad8ae20d1994745175f2e0bc28f9f0f4686c15201c7ae20c8
---

# HelpURLAttribute

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provide a custom documentation URL for a class.

The provided URL is expected to be an absolute path. If no file is found at the URL, the path is resolved relative to the Unity documentation, which can be either the manual or scripting reference.

```csharp
using UnityEngine;
using UnityEditor;

[HelpURL("http://example.com/docs/MyComponent.html")]
public class MyComponent
{
}
```

### Properties

| Property | Description |
| --- | --- |
| [URL](HelpURLAttribute.URL.md) | The documentation URL specified for this class. |

### Constructors

| Constructor | Description |
| --- | --- |
| [HelpURLAttribute](HelpURLAttribute-ctor.md) | Initialize the HelpURL attribute with a documentation url. |
