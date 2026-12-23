---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IListPropertyVisitor.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IListPropertyVisitor.Visit.html"
source_sha256: 55364f98f84972f6ce80ee132759082ec4a2265a0c9a9c8067eec403e285eade
---

# [IListPropertyVisitor](Unity.Properties.IListPropertyVisitor.md).Visit

## Declaration

```csharp
public void Visit(Property<TContainer,TList> property,
ref TContainer container,
ref TList list);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property being visited. |
| container | The container being visited. |
| list | The list value. |

### Description

Implement this method to accept visitation for a specialized list property.

This method is invoked by IListPropertyAccept\_1
