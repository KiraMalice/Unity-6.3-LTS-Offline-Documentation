---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.RemoveIfAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.RemoveIfAttribute-ctor.html"
source_sha256: bb3373f9afd23c1b90ad31d2f070e26b82585e6fd70d95d6f227a152d1dc23a2
---

# RemoveIfAttribute Constructor

## Declaration

```csharp
public RemoveIfAttribute(object condition,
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

Remove the specified shader keywords from the build if the data field matches the condition.

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).
