import api from "./api";

export const findRoutes = async (routeData) => {
  const response = await api.post("routes/", routeData);
  return response.data;
};