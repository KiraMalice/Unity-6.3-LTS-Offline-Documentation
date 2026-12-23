---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FindObjectsInactive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FindObjectsInactive.html"
source_sha256: e7773d9311e09a42e94c3e75739eed283539edc6d15b144e830ab211f9d47b34
---

# FindObjectsInactive

enumeration

## Declaration

```csharp

```

### Description

Options to control whether object find functions return inactive objects.

The Object.FindObjectsByType(), Object.FindFirstObjectByType() and Object.FindAnyObjectByType() functions can take a parameter of this type to indicate whether they should include inactive
objects in the array of objects they return. By default, these functions exclude inactive objects.  
  
Additional resources: [Object.FindObjectsByType](Object.FindObjectsByType.md), [Object.FindFirstObjectByType](Object.FindFirstObjectByType.md), [Object.FindAnyObjectByType](Object.FindAnyObjectByType.md)

### Properties

| Property | Description |
| --- | --- |
| [Exclude](FindObjectsInactive.Exclude.md) | Don't include inactive objects in the array of objects that the function returns. |
| [Include](FindObjectsInactive.Include.md) | Include inactive objects in the array of objects that the function returns. |
