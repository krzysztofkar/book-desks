export interface AuthUser {
  username: string;
  fullName: string;
  role: string;
}

export interface Employee {
  id: number;
  name: string;
  department: string;
  deskId: string | null;
}
