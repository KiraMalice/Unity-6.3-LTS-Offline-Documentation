---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IDictionaryPropertyAccept_1.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IDictionaryPropertyAccept_1.Accept.html"
source_sha256: f8f8c58de85db07751a86c2c9a125f08cd2c80ea185fb60d85e44f8f70ffca7b
---

# [IDictionaryPropertyAccept<T0>](Unity.Properties.IDictionaryPropertyAccept_1.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.IDictionaryPropertyVisitor visitor,
Property<TContainer,TDictionary> property,
ref TContainer container,
ref TDictionary dictionary);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |
| property | The property being visited. |
| container | The container being visited. |
| dictionary | The dictionary value. |

### Description

Call this method to invoke IDictionaryPropertyVisitor.Visit{TContainer, TDictionary, TKey, TValue}.

This method is used to join the container, the key and the value type.
