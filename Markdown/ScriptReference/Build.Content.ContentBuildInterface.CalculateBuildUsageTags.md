---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.CalculateBuildUsageTags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.CalculateBuildUsageTags.html"
source_sha256: 4546ecf857f4499f8f590298f2cf0c6f2c1819fbf99244a37cdd5b628a84c409
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).CalculateBuildUsageTags

## Declaration

```csharp
public static void CalculateBuildUsageTags(ObjectIdentifier[] objectIDs,
ObjectIdentifier[] dependentObjectIDs,
Build.Content.BuildUsageTagGlobal globalUsage,
Build.Content.BuildUsageTagSet usageSet);
```

## Declaration

```csharp
public static void CalculateBuildUsageTags(ObjectIdentifier[] objectIDs,
ObjectIdentifier[] dependentObjectIDs,
Build.Content.BuildUsageTagGlobal globalUsage,
Build.Content.BuildUsageTagSet usageSet,
Build.Content.BuildUsageCache usageCache);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectIDs | Objects that will have their build usage calculated. |
| dependentObjectIDs | Objects that reference the Objects being calculated. |
| globalUsage | Lighting information used by the build. |
| usageSet | The BuildUsageTagSet where the calculated usage information will be stored. |
| usageCache | Optional cache object to use for improving performance with multiple calls to this api. |

### Description

Calculates the build usage of a set of objects.

Internal use only. See note on [ContentBuildInterface](Build.Content.ContentBuildInterface.md).  
  
To calculate how any given Object is being used in a build, we need two pieces of information. First, we need to know that Object's dependents, or in other words, what references that Object. For example, for a Shader, we would need to know the list Materials that reference that shader. Second, we need the combined lighting information for Scenes where the Object can be used. Using these two pieces of information, we calculate the correct usage information for an Object, and then store that information in the [BuildUsageTagSet](Build.Content.BuildUsageTagSet.md).
