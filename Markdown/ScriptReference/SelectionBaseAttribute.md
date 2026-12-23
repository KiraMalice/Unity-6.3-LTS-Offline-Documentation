---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SelectionBaseAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SelectionBaseAttribute.html"
source_sha256: 4b817eab93166c687b95c684414998e6dee8a241e6829e4be0b5e6b42a920d5b
---

# SelectionBaseAttribute

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Add this attribute to a script class to mark its GameObject as a selection base object for Scene View picking.

In the Unity Scene View, when clicking to select objects, Unity will try to figure out the best object to select for you. If you click on an object that is part of a Prefab, the root of the Prefab is selected, because a Prefab root is treated as a selection base. You can make other objects be treated as selection base too. You need to create a script class with the SelectionBase attribute, and then you need to add that script to the GameObject.
