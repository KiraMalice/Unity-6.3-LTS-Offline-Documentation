---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ObjectIndexer.IndexWord.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ObjectIndexer.IndexWord.html"
source_sha256: 385142ee67c95cddfc90ccdd1cf35e7a6f2def9a845a5072000488b67bd68eda
---

# [ObjectIndexer](Search.ObjectIndexer.md).IndexWord

## Declaration

```csharp
public void IndexWord(int documentIndex,
string word);
```

## Declaration

```csharp
public void IndexWord(int documentIndex,
string word,
int scoreModifier);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentIndex | Document where the indexed word was found. |
| word | Word to add to the index. |
| scoreModifier | Modifier to apply to the base match score for a specific word. |

### Description

Adds a new word coming from a specific document to the index.

The following example indexes a word that can be used to search indexed prefabs with `myawesomeword`, `myawe`, etc.

```csharp
[CustomObjectIndexer(typeof(GameObject))]
static void IndexGameObject(CustomObjectIndexerTarget target, ObjectIndexer indexer)
{
    var go = target.target as GameObject;
    if (go == null)
        return;

    indexer.IndexWord(target.documentIndex, "myawesomeword", 0);
}
```

---

## Declaration

```csharp
Obsolete 


public void IndexWord(int documentIndex,
ref string word,
bool exact,
int scoreModifier);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentIndex | Document where the indexed word was found. |
| word | Word to add to the index. |
| exact | If true, we will also store an exact match entry for this word. |
| scoreModifier | Modifier to apply to the base match score for a specific word. |

### Description

Adds a new word coming from a specific document to the index. The word will be added with multiple variations allowing partial search.

The following example indexes a word that can be used to search indexed prefabs with `myawesomeword`, `myawe`, etc.

---

## Declaration

```csharp
Obsolete 


public void IndexWord(int documentIndex,
ref string word,
int maxVariations,
bool exact,
int scoreModifier);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentIndex | Document where the indexed word was found. |
| word | Word to add to the index. |
| maxVariations | **Maximum number of variations to compute. Cannot be higher than the length of the word.** |
| exact | If true, the indexer will also store an exact match entry for this word. |
| scoreModifier | Modifier to apply to the base match score for a specific word. |

### Description

The word will be added with a maximum of variation. This can be used to save some space for very large words.
