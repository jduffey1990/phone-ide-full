A parent uses this star rating as:

```vue
<StarRating v-model="score" />
```

The `<script setup>` block is empty.
Declare `rating` there so that clicking a star changes the parent's `score`, and the stars follow when the parent changes `score` itself.
A rating that was never set is `0`.
