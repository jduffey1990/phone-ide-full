`SortedList` owns the sorting; the parent should own what each row looks like:

```vue
<SortedList :items="users" sort-by="name" v-slot="{ item, index }">
  {{ index + 1 }}. {{ item.name }} ({{ item.email }})
</SortedList>
```

Fill in the row: the empty `<li>` in the template.
When the parent gives no template, each row shows `item[sortBy]`.
