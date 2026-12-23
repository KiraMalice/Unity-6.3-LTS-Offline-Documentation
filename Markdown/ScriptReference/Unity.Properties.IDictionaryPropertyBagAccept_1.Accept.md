---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IDictionaryPropertyBagAccept_1.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IDictionaryPropertyBagAccept_1.Accept.html"
source_sha256: 62fcc2bda3b6dd249b9fb05f654785877e026deb5684e9d8f6222b02bc23604e
---

# [IDictionaryPropertyBagAccept<T0>](Unity.Properties.IDictionaryPropertyBagAccept_1.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.IDictionaryPropertyBagVisitor visitor,
ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |
| container | The container being visited. |

### Description

Call this method to invoke IDictionaryPropertyBagVisitor.Visit{TDictionary, TKey, TValue} with the strongly typed container.
