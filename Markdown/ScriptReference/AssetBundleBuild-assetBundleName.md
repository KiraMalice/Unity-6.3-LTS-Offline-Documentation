---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleBuild-assetBundleName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleBuild-assetBundleName.html"
source_sha256: 02487af14099032c0b6296be0532197979ea618fbfe5f5e859e3829459ad281f
---

# [AssetBundleBuild](AssetBundleBuild.md).assetBundleName

## Declaration

```csharp
public string assetBundleName;
```

### Description

AssetBundle name.

When building an AssetBundle this property is converted to lowercase and used as the filename of the AssetBundle. On platforms with case sensitive file systems, such as Linux, the AssetBundle load would fail unless the lowercase form of the AssetBundle name is specified. To avoid surprises we recommend choosing a lowercase name for your AssetBundle.   
   
The name may start with folder names, for example "level1/materials/bundle\_a", in which case the build creates those as subfolders of the output path.   
   
The provided name can end with a file extension, but typically AssetBundles are built with no extension because of the way AssetBundle variants work.   
   
In the case of AssetBundle variants, the name of the AssetBundle file is this string, concatenated with the [AssetBundleBuild.assetBundleVariant](AssetBundleBuild-assetBundleVariant.md) property as its extension, and all converted to lowercase.
