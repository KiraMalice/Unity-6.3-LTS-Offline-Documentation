---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Manifest.ElementsList_1.GetElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Manifest.ElementsList_1.GetElement.html"
source_sha256: 08261d159e01f75a4899d0f32f26b07e7bc332297c410dff2b73813308629298
---

# [ElementsList<T0>](Unity.Android.Gradle.Manifest.ElementsList_1.md).GetElement

## Declaration

```csharp
public T GetElement(uint elementID);
```

## Declaration

```csharp
public T GetElement(Dictionary<string,string> attributes);
```

## Declaration

```csharp
public T GetElement(string name,
Dictionary<string,string> attributes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| elementID | Element ID. |
| attributes | Dictionary of attributes that the element must include. |
| name | Element name. |

### Returns

**T**
The element from the list that matches the parameter. If there isn't a match, returns null.

### Description

Gets an element from the list.
