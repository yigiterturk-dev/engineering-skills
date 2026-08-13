export async function listEverything(db: any) {
  return db.user.findMany({ where: { active: true } });
}
