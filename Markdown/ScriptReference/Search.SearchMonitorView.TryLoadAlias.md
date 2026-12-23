---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchMonitorView.TryLoadAlias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchMonitorView.TryLoadAlias.html"
source_sha256: 8fcce50d8eb91f8c630547a7fa388ef9753df8c0c564bbbb65248923257d9a49
---

# [SearchMonitorView](Search.SearchMonitorView.md).TryLoadAlias

## Declaration

```csharp
public bool TryLoadAlias(Search.PropertyDatabaseRecordKey recordKey,
out string alias);
```

### Parameters

| Parameter | Description |
| --- | --- |
| recordKey | Property key. |
| alias | Property alias. |

### Returns

**bool**
Returns true if the property has an alias.

### Description

Gets a property alias if any.
