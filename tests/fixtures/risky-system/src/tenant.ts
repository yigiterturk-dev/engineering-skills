export async function listUsers(db: any) {
  return db.user.findMany({ where: { active: true } });
}

export async function listTenantUsers(db: any, tenantId: string) {
  return db.user.findMany({ where: { tenantId } });
}
