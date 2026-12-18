// mongosh | Q5 (PDF pp. 60–61). Page numbers are inclusive.
db.articles.aggregate([
  { $match: { "journal.last_page": { $type: "number" },
              "journal.start_page": { $type: "number" } } },
  { $match: { $expr: { $lt: [
    { $subtract: ["$journal.last_page", "$journal.start_page"] }, 3
  ] } } },
  { $unwind: "$sections" },
  { $unwind: "$sections.images" },
  { $group: { _id: "$_id", title: { $first: "$title" }, images: { $sum: 1 } } },
  { $match: { images: { $gt: 10 } } },
  { $sort: { images: -1, _id: 1 } }
]).forEach(doc => printjson(doc));

// Q9 (PDF pp. 67–68). Count section text once, regardless of subsection count.
db.articles.aggregate([
  { $unwind: "$sections" },
  { $project: {
    title: 1,
    paragraphs: { $add: [
      { $size: { $ifNull: ["$sections.paragraphs", []] } },
      { $reduce: {
        input: { $ifNull: ["$sections.subsections", []] },
        initialValue: 0,
        in: { $add: ["$$value", { $size: { $ifNull: ["$$this.paragraphs", []] } }] }
      } }
    ] }
  } },
  { $group: { _id: "$_id", title: { $first: "$title" },
              paragraphs: { $sum: "$paragraphs" } } },
  { $sort: { paragraphs: -1, _id: 1 } },
  { $limit: 10 }
]).forEach(doc => printjson(doc));

// C2 (PDF pp. 72–73). Definition only. Use on a test collection.
// Check for namesakes before applying a name-based update.
function updateBiography(collection, name, surname, bio) {
  return collection.updateMany(
    { researchers: { $elemMatch: { name, surname } } },
    { $set: { "researchers.$[person].bio": bio } },
    { arrayFilters: [{ "person.name": name, "person.surname": surname }] }
  );
}
