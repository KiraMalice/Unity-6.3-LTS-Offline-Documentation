---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.RemoveIfNotAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.RemoveIfNotAttribute-ctor.html"
source_sha256: 77180b5fb1043ae315114e41043eb4ed4dd65c871d0710196dbeeb50bcf4ed68
---

# RemoveIfNotAttribute Constructor

## Declaration

```csharp
public RemoveIfNotAttribute(object condition,
bool overridePriority,
string filePath,
int lineNumber,
params string[] keywordNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| condition | Unity compares the data field to this value. The outcome determines the filter behavior. |
| overridePriority | Whether this filter attribute overrides filter attributes that are already active on the same keywords. The default is `false`. |
| filePath | The path of the file this attribute is in. Automatically filled by default. |
| lineNumber | The line number of this attribute. Automatically filled by default. |
| keywordNames | An array of shader keyword names the filter attribute will apply to. |

### Description

Remove the specified shader keywords from the build if the data field doesn't match the condition.

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).
