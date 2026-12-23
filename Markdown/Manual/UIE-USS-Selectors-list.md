---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/UIE-USS-Selectors-list.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/UIE-USS-Selectors-list.html"
source_sha256: c28208d9ecd10b784652ef07d537f2cdafbf4bc19b68ab10cf54f153890f9cbe
---

# Selector lists

A selector list is a comma-separated list of selectors that share the same style rule.

## Syntax

A selector list consists of multiple selectors separated by commas:

```
selector1, selector2 {...}
```

## Example

The following two USS snippets have the same effect.

```
#container2 {
  background-color: pink;
  border-radius: 10px;
}

Button {
  background-color: pink;
  border-radius: 10px;
}
```

```
#container2, Button {
   background-color: pink;
     border-radius: 10px;
 }
```

## Additional resources

- [Best practices for USS](UIE-USS-WritingStyleSheets.md)
