---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IDictionaryPropertyVisitor.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IDictionaryPropertyVisitor.Visit.html"
source_sha256: dbb6c19dd0d569fcae5dcc687b720de9db9f349590b3760829935399e3732122
---

# [IDictionaryPropertyVisitor](Unity.Properties.IDictionaryPropertyVisitor.md).Visit

## Declaration

```csharp
public void Visit(Property<TContainer,TDictionary> property,
ref TContainer container,
ref TDictionary dictionary);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property being visited. |
| container | The container being visited. |
| dictionary | The dictionary value. |

### Description

Implement this method to accept visitation for a specialized dictionary property.

This method is invoked by IDictionaryPropertyAccept\_1
